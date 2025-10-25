# Referenced from blueprint:python_log_in_with_replit
import os
import uuid
from datetime import datetime
from flask import session, render_template, request, redirect, url_for, jsonify, send_file
from werkzeug.utils import secure_filename
from app import app, db
from models import User, Analysis, ContactSubmission
from replit_auth import require_login, make_replit_blueprint
from flask_login import current_user
import stripe

stripe.api_key = os.environ.get('STRIPE_SECRET_KEY')

app.register_blueprint(make_replit_blueprint(), url_prefix="/auth")

@app.before_request
def make_session_permanent():
    session.permanent = True

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in {'zip', 'json'}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return jsonify({'error': 'No file part'}), 400
    
    file = request.files['file']
    
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400
    
    if not allowed_file(file.filename):
        return jsonify({'error': 'Invalid file type. Please upload .zip or .json files'}), 400
    
    filename = secure_filename(file.filename)
    upload_uuid = str(uuid.uuid4())
    upload_dir = os.path.join(app.config['UPLOAD_FOLDER'], upload_uuid)
    os.makedirs(upload_dir, exist_ok=True)
    
    file_path = os.path.join(upload_dir, filename)
    file.save(file_path)
    file_size = os.path.getsize(file_path)
    
    analysis = Analysis(
        file_name=filename,
        file_path=file_path,
        file_size=file_size,
        analysis_status='pending'
    )
    
    if current_user.is_authenticated:
        analysis.user_id = current_user.id
        analysis.email = current_user.email
        if current_user.subscription_tier in ['gaps_report', 'coaching']:
            analysis.payment_status = 'paid'
            analysis.tier_purchased = current_user.subscription_tier
    
    db.session.add(analysis)
    db.session.commit()
    
    return jsonify({
        'success': True,
        'analysis_id': analysis.id,
        'message': 'File uploaded successfully'
    })

@app.route('/analysis/<int:analysis_id>/results')
def analysis_results(analysis_id):
    analysis = Analysis.query.get_or_404(analysis_id)
    
    has_access = False
    if current_user.is_authenticated:
        if analysis.user_id == current_user.id or current_user.is_admin:
            has_access = True
    
    return render_template('results.html', 
                         analysis=analysis, 
                         has_paid_access=has_access or analysis.payment_status == 'paid')

@app.route('/create-checkout-session', methods=['POST'])
def create_checkout_session():
    data = request.get_json()
    analysis_id = data.get('analysis_id')
    tier = data.get('tier', 'gaps_report')
    
    analysis = Analysis.query.get_or_404(analysis_id)
    
    try:
        YOUR_DOMAIN = os.environ.get('REPLIT_DEV_DOMAIN', 
                      os.environ.get('REPLIT_DOMAINS', 'localhost:5000').split(',')[0])
        
        if tier == 'gaps_report':
            checkout_session = stripe.checkout.Session.create(
                line_items=[{
                    'price_data': {
                        'currency': 'usd',
                        'product_data': {
                            'name': 'AI Gaps Report',
                            'description': 'Full personalized improvement plan with 30-day practice guide',
                        },
                        'unit_amount': 1000,
                    },
                    'quantity': 1,
                }],
                mode='payment',
                success_url=f'https://{YOUR_DOMAIN}/payment/success?session_id={{CHECKOUT_SESSION_ID}}&analysis_id={analysis_id}',
                cancel_url=f'https://{YOUR_DOMAIN}/analysis/{analysis_id}/results',
                metadata={
                    'analysis_id': analysis_id,
                    'tier': tier
                }
            )
        else:
            checkout_session = stripe.checkout.Session.create(
                line_items=[{
                    'price_data': {
                        'currency': 'usd',
                        'product_data': {
                            'name': 'AI Performance Coaching',
                            'description': 'Monthly coaching with weekly calls and direct access',
                        },
                        'unit_amount': 10000,
                        'recurring': {
                            'interval': 'month',
                        },
                    },
                    'quantity': 1,
                }],
                mode='subscription',
                success_url=f'https://{YOUR_DOMAIN}/payment/success?session_id={{CHECKOUT_SESSION_ID}}&analysis_id={analysis_id}',
                cancel_url=f'https://{YOUR_DOMAIN}/analysis/{analysis_id}/results',
                metadata={
                    'analysis_id': analysis_id,
                    'tier': tier
                }
            )
        
        return jsonify({'url': checkout_session.url})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/buy-direct/<tier>', methods=['POST'])
def buy_direct(tier):
    try:
        YOUR_DOMAIN = os.environ.get('REPLIT_DEV_DOMAIN', 
                      os.environ.get('REPLIT_DOMAINS', 'localhost:5000').split(',')[0])
        
        if tier == 'gaps_report':
            checkout_session = stripe.checkout.Session.create(
                line_items=[{
                    'price_data': {
                        'currency': 'usd',
                        'product_data': {
                            'name': 'AI Gaps Report',
                            'description': 'Full personalized improvement plan with 30-day practice guide',
                        },
                        'unit_amount': 1000,
                    },
                    'quantity': 1,
                }],
                mode='payment',
                success_url=f'https://{YOUR_DOMAIN}/payment/success?session_id={{CHECKOUT_SESSION_ID}}',
                cancel_url=f'https://{YOUR_DOMAIN}/',
                metadata={'tier': tier, 'direct_purchase': 'true'}
            )
        elif tier == 'coaching':
            checkout_session = stripe.checkout.Session.create(
                line_items=[{
                    'price_data': {
                        'currency': 'usd',
                        'product_data': {
                            'name': 'AI Performance Coaching',
                            'description': 'Monthly coaching with weekly calls and direct access',
                        },
                        'unit_amount': 10000,
                        'recurring': {'interval': 'month'},
                    },
                    'quantity': 1,
                }],
                mode='subscription',
                success_url=f'https://{YOUR_DOMAIN}/payment/success?session_id={{CHECKOUT_SESSION_ID}}',
                cancel_url=f'https://{YOUR_DOMAIN}/',
                metadata={'tier': tier, 'direct_purchase': 'true'}
            )
        else:
            return jsonify({'error': 'Invalid tier'}), 400
        
        return jsonify({'url': checkout_session.url})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/payment/success')
def payment_success():
    session_id = request.args.get('session_id')
    analysis_id = request.args.get('analysis_id')
    
    if not session_id:
        return redirect(url_for('index'))
    
    try:
        checkout_session = stripe.checkout.Session.retrieve(session_id)
        
        if checkout_session.payment_status == 'paid':
            tier = checkout_session.metadata.get('tier', 'gaps_report')
            is_direct_purchase = checkout_session.metadata.get('direct_purchase') == 'true'
            
            if is_direct_purchase:
                if not current_user.is_authenticated:
                    session['pending_purchase'] = {
                        'tier': tier,
                        'stripe_payment_id': checkout_session.payment_intent if checkout_session.mode == 'payment' else checkout_session.subscription,
                        'stripe_customer_id': checkout_session.customer,
                        'amount': checkout_session.amount_total / 100 if checkout_session.amount_total else 100
                    }
                    return redirect(url_for('replit_auth.login'))
                
                current_user.subscription_tier = tier
                current_user.subscription_status = 'active'
                current_user.stripe_customer_id = checkout_session.customer
                if tier == 'coaching' and checkout_session.subscription:
                    current_user.stripe_subscription_id = checkout_session.subscription
                elif tier == 'gaps_report' and checkout_session.payment_intent:
                    current_user.stripe_payment_id = checkout_session.payment_intent
                db.session.commit()
                
                return redirect(url_for('dashboard'))
            
            else:
                analysis = Analysis.query.get(analysis_id)
                if analysis:
                    analysis.payment_status = 'paid'
                    analysis.stripe_payment_id = checkout_session.payment_intent
                    analysis.payment_amount = checkout_session.amount_total / 100
                    analysis.tier_purchased = tier
                    
                    if current_user.is_authenticated:
                        analysis.user_id = current_user.id
                        analysis.email = current_user.email
                    
                    db.session.commit()
                
                return redirect(url_for('analysis_results', analysis_id=analysis_id))
        
        return redirect(url_for('index'))
    except Exception as e:
        return f"Error: {str(e)}", 500

@app.route('/contact', methods=['POST'])
def contact_submit():
    data = request.form
    
    contact = ContactSubmission(
        name=data.get('name'),
        email=data.get('email'),
        company=data.get('company'),
        team_size=data.get('team_size'),
        message=data.get('message')
    )
    
    db.session.add(contact)
    db.session.commit()
    
    return jsonify({'success': True, 'message': 'Thank you! We\'ll be in touch soon.'})

@app.route('/dashboard')
@require_login
def dashboard():
    pending_purchase = session.pop("pending_purchase", None)
    if pending_purchase:
        current_user.subscription_tier = pending_purchase['tier']
        current_user.subscription_status = 'active'
        current_user.stripe_customer_id = pending_purchase.get('stripe_customer_id')
        if pending_purchase['tier'] == 'coaching':
            current_user.stripe_subscription_id = pending_purchase.get('stripe_payment_id')
        else:
            current_user.stripe_payment_id = pending_purchase.get('stripe_payment_id')
        db.session.commit()
    
    user_analyses = Analysis.query.filter_by(user_id=current_user.id).order_by(Analysis.upload_date.desc()).all()
    return render_template('dashboard.html', analyses=user_analyses)

@app.route('/admin')
@require_login
def admin_dashboard():
    if not current_user.is_admin:
        return "Access denied", 403
    
    pending_analyses = Analysis.query.filter_by(analysis_status='pending').order_by(Analysis.upload_date.desc()).all()
    completed_analyses = Analysis.query.filter_by(analysis_status='complete').order_by(Analysis.upload_date.desc()).limit(20).all()
    contacts = ContactSubmission.query.order_by(ContactSubmission.submitted_at.desc()).all()
    
    total_uploads = Analysis.query.count()
    total_revenue = db.session.query(db.func.sum(Analysis.payment_amount)).scalar() or 0
    paid_count = Analysis.query.filter(Analysis.payment_status == 'paid').count()
    
    stats = {
        'total_uploads': total_uploads,
        'total_revenue': total_revenue,
        'paid_count': paid_count,
        'conversion_rate': (paid_count / total_uploads * 100) if total_uploads > 0 else 0
    }
    
    return render_template('admin/dashboard.html', 
                         pending=pending_analyses,
                         completed=completed_analyses,
                         contacts=contacts,
                         stats=stats)

@app.route('/admin/analysis/<int:analysis_id>', methods=['GET', 'POST'])
@require_login
def admin_analysis_detail(analysis_id):
    if not current_user.is_admin:
        return "Access denied", 403
    
    analysis = Analysis.query.get_or_404(analysis_id)
    
    if request.method == 'POST':
        basic_results = request.form.get('basic_results')
        full_results = request.form.get('full_results')
        
        import json
        try:
            if basic_results:
                analysis.basic_results = json.loads(basic_results)
            if full_results:
                analysis.full_results = json.loads(full_results)
            
            analysis.analysis_status = 'complete'
            db.session.commit()
            
            return redirect(url_for('admin_dashboard'))
        except json.JSONDecodeError as e:
            return f"Invalid JSON: {str(e)}", 400
    
    return render_template('admin/analysis_detail.html', analysis=analysis)

@app.route('/admin/download/<int:analysis_id>')
@require_login
def admin_download_file(analysis_id):
    if not current_user.is_admin:
        return "Access denied", 403
    
    analysis = Analysis.query.get_or_404(analysis_id)
    return send_file(analysis.file_path, as_attachment=True)
