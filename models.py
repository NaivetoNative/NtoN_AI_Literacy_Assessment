# Referenced from blueprint:python_log_in_with_replit
from datetime import datetime
from app import db
from flask_dance.consumer.storage.sqla import OAuthConsumerMixin
from flask_login import UserMixin
from sqlalchemy import UniqueConstraint

class User(UserMixin, db.Model):
    __tablename__ = 'users'
    id = db.Column(db.String, primary_key=True)
    email = db.Column(db.String, unique=True, nullable=True)
    first_name = db.Column(db.String, nullable=True)
    last_name = db.Column(db.String, nullable=True)
    profile_image_url = db.Column(db.String, nullable=True)
    
    stripe_customer_id = db.Column(db.String, nullable=True)
    stripe_subscription_id = db.Column(db.String, nullable=True)
    stripe_payment_id = db.Column(db.String, nullable=True)
    subscription_tier = db.Column(db.String, default='free')
    subscription_status = db.Column(db.String, default='inactive')
    is_admin = db.Column(db.Boolean, default=False)
    
    created_at = db.Column(db.DateTime, default=datetime.now)
    updated_at = db.Column(db.DateTime, default=datetime.now, onupdate=datetime.now)
    
    analyses = db.relationship('Analysis', backref='user', lazy=True)

class OAuth(OAuthConsumerMixin, db.Model):
    user_id = db.Column(db.String, db.ForeignKey(User.id))
    browser_session_key = db.Column(db.String, nullable=False)
    user = db.relationship(User)

    __table_args__ = (UniqueConstraint(
        'user_id',
        'browser_session_key',
        'provider',
        name='uq_user_browser_session_key_provider',
    ),)

class Analysis(db.Model):
    __tablename__ = 'analyses'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.String, db.ForeignKey('users.id'), nullable=True)
    email = db.Column(db.String, nullable=True)
    
    upload_date = db.Column(db.DateTime, default=datetime.now)
    file_name = db.Column(db.String, nullable=False)
    file_path = db.Column(db.String, nullable=False)
    file_size = db.Column(db.Integer)
    
    analysis_status = db.Column(db.String, default='pending')
    basic_results = db.Column(db.JSON, nullable=True)
    full_results = db.Column(db.JSON, nullable=True)
    
    payment_status = db.Column(db.String, default='free')
    payment_amount = db.Column(db.Float, nullable=True)
    stripe_payment_id = db.Column(db.String, nullable=True)
    tier_purchased = db.Column(db.String, default='free')

class ContactSubmission(db.Model):
    __tablename__ = 'contact_submissions'
    id = db.Column(db.Integer, primary_key=True)
    submitted_at = db.Column(db.DateTime, default=datetime.now)
    name = db.Column(db.String, nullable=False)
    email = db.Column(db.String, nullable=False)
    company = db.Column(db.String, nullable=True)
    team_size = db.Column(db.String, nullable=True)
    message = db.Column(db.Text, nullable=True)
    status = db.Column(db.String, default='new')
    notes = db.Column(db.Text, nullable=True)
