# AI Literacy Assessment Application

## Overview
A web application that analyzes ChatGPT conversation logs to provide AI literacy assessments. Built with Python Flask, PostgreSQL, Tailwind CSS, Stripe Checkout, and Replit Auth.

## Project Goals
- Provide free basic AI literacy scoring from uploaded ChatGPT conversations
- Offer paid tiers: $10 one-time AI Gaps Report and $100/month AI Performance Coaching
- Support dual purchase flows: buy-before-upload OR upload-before-purchase
- Manual analysis workflow for MVP (admin downloads files, pastes JSON results)

## Current State
**Completed Features:**
- ✅ User authentication via Replit Auth (OAuth)
- ✅ Landing page with file upload (500 MB limit, .zip/.json files)
- ✅ PostgreSQL database with User and Analysis models
- ✅ Dual purchase flows:
  - Path A: Upload free → See results → Pay to unlock
  - Path B: Buy directly → Login (if needed) → Upload → Full access immediately
- ✅ Stripe integration with proper identifier tracking:
  - stripe_customer_id for all users
  - stripe_subscription_id for coaching tier
  - stripe_payment_id for gaps_report tier
- ✅ Pending purchase handling for logged-out buyers
- ✅ Dashboard showing user's analyses and subscription tier
- ✅ Admin dashboard for manual analysis workflow
- ✅ Waitlist for future features

## Recent Changes (October 25, 2025)
- Added dual purchase flow support: users can now buy before uploading OR after uploading
- Implemented proper Stripe identifier persistence for all purchase scenarios
- Added pending purchase handling for users who buy while logged out
- Created User model fields: stripe_customer_id, stripe_subscription_id, stripe_payment_id
- Updated OAuth callback and dashboard to apply pending purchases after login
- Ensured uploads from paid users automatically get full access

## Architecture

### Database Models (models.py)
- **User**: Stores user info, Stripe associations, subscription tier/status
- **Analysis**: Stores uploaded files, analysis results, payment status
- **OAuth**: Manages Replit Auth sessions

### Key Routes (routes.py)
- `/`: Landing page with pricing cards and upload
- `/upload`: Handles file uploads, auto-links to authenticated users
- `/buy/<tier>/<analysis_id>`: Post-upload purchase flow
- `/buy-direct/<tier>`: Pre-upload direct purchase flow
- `/payment/success`: Handles Stripe payment success, applies pending purchases
- `/dashboard`: User dashboard showing analyses and tier
- `/admin`: Admin dashboard for manual analysis workflow
- `/results/<id>`: Shows analysis results (free or paid based on tier)

### Stripe Integration (routes.py)
- One-time checkout for $10 AI Gaps Report (stores payment_intent ID)
- Subscription checkout for $100/month AI Performance Coaching (stores subscription ID)
- Customer portal for subscription management
- Proper identifier tracking for refunds, renewals, cancellations

### Authentication (replit_auth.py)
- Replit Auth OAuth integration
- Pending purchase application after login
- Session-based authentication with token refresh

## File Structure
```
/
├── app.py              # Flask app initialization
├── main.py             # Entry point with Gunicorn
├── models.py           # Database models
├── routes.py           # All application routes
├── replit_auth.py      # Replit Auth OAuth integration
├── templates/
│   ├── index.html      # Landing page
│   ├── dashboard.html  # User dashboard
│   ├── results.html    # Analysis results page
│   └── admin/
│       └── dashboard.html  # Admin dashboard
└── uploads/            # User uploaded files

```

## User Preferences
- Using Replit Auth for easier implementation (no custom auth needed)
- Manual analysis workflow for MVP (admin-driven)
- Tailwind CSS for styling
- Freemium pricing model with clear upgrade paths

## Deployment
- Production deployment configured with Gunicorn
- PostgreSQL database (Neon-backed via Replit)
- Environment secrets: DATABASE_URL, SESSION_SECRET, STRIPE_SECRET_KEY
- Workflow: Server runs `gunicorn --bind=0.0.0.0:5000 --reuse-port main:app`

## Next Steps
- Add Stripe webhook handling for subscription events
- Implement actual AI analysis logic (currently manual)
- Add more detailed results visualization
- Email notifications for completed analyses
- Customer portal integration for subscription management
