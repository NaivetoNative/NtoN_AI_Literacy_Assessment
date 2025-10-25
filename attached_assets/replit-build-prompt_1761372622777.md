# Build Prompt for Replit Agent

## Project Overview
Build a web application for AI literacy assessment. Users upload ChatGPT conversation logs, get a free basic score, and can pay $10 to unlock a full improvement plan.

**Business Model:**
- Free: Upload → Basic score (lead gen + dataset growth)
- $10: Unlock full personalized improvement plan
- $100/mo: Ongoing coaching + monthly re-analysis + certification
- Enterprise: Contact form for team assessments

---

## Core User Flow

### Free Tier Flow (Most Users)
1. Land on page → Upload ChatGPT export
2. Show "Analyzing..." (30-60 seconds)
3. Display results page with:
   - Overall score (X/10)
   - Level band (1-3, 4-6, 7-8, 9-10)
   - 5 competency scores with bar charts
   - 2-3 sentence summary
   - **BLURRED "Improvement Plan" section** (visible but unreadable)
4. CTA: "Unlock Your Improvement Plan - $10"

### Paid Report Flow
1. Click "Unlock - $10" → Stripe checkout
2. After payment → Create account (email from Stripe)
3. **Unlock same results page** (unblur improvement plan)
4. Send email with PDF copy

### Coaching Flow
1. Click "Start Coaching - $100/mo" → Stripe subscription
2. After payment → Create account → Dashboard
3. Dashboard: Upload logs, schedule calls, view progress

### Power User Flow (Files >500 MB)
1. Try to upload large file
2. Frontend blocks upload
3. Show modal: "🚀 Wow, You're a Power User!"
4. Offer Calendly scheduling link
5. Track analytics event

---

## Pages to Build

### 1. Landing Page (Public)

**Hero Section:**
```
Headline: You're Using ChatGPT Wrong
Subheadline: (I can prove it with your own conversation history)

Body:
I've analyzed 2,300+ ChatGPT conversations and discovered:
90% of users are stuck at Level 4-5 when they could be at Level 7+

The difference? About 15 hours per week of productivity.

[PROMINENT UPLOAD FORM]
- Drag & drop or browse
- "Upload your ChatGPT export to get your free score"
- Max 500 MB
- Shows upload progress bar
```

**How It Works (3 steps):**
1. Upload your ChatGPT history (free)
2. See your AI literacy score instantly
3. Upgrade to unlock your personalized improvement plan ($10)

**Export Instructions (Expandable):**
```
How to Export Your ChatGPT History:

1. Go to chat.openai.com
2. Click profile icon → Settings → Data controls
3. Click "Export data" → "Confirm export"
4. Wait for email (5-10 minutes)
5. Download .zip file
6. Upload here
```

**Pricing Cards (3 visible):**

Card 1: Free Score
- Upload & analyze
- Overall score + 5 competencies
- Level classification
- Brief summary
- [Already included - Upload above]

Card 2: AI Gaps Report - $10
- Everything in Free
- Full 1-page improvement plan
- Specific techniques for YOUR gaps
- Rewritten examples from YOUR logs
- 30-day practice plan
- [Unlock After Free Score]

Card 3: AI Performance Coaching - $100/month
- Everything in Gaps Report
- Monthly re-analysis
- 30-min weekly coaching calls
- Direct access (Slack/WhatsApp)
- Custom workflows
- Official certification at Level 7+
- [Start Coaching]
- Badge: "Limited to 10 clients"

Card 4: Team Assessment - Custom
- Assess entire team
- Team dashboard
- Identify champions & gaps
- Training recommendations
- [Contact for Pricing]

**Trust Section:**
- "Your data deleted after analysis"
- "2,347 people analyzed this week" (dynamic counter)
- "Only anonymous patterns retained"

**FAQ (Expandable Sections):**

Q: Is my data safe?
A: Your logs are analyzed and immediately deleted. We only keep aggregated insights (like average prompt length) to improve our algorithm. Your actual conversations are never stored.

Q: Can't I just ask ChatGPT to analyze my logs?
A: You could, but it won't tell you what you don't know to ask. My analysis framework comes from patterns across 2,300+ conversations.

Q: What if I'm already advanced?
A: Great! You'll either get validation or discover blind spots. Many Level 7+ users are surprised by what they're missing.

Q: How do I export my ChatGPT history?
A: [Same instructions as above]

Q: How accurate is this?
A: Scoring is based on patterns from 2,300+ real conversations and validated against AI literacy research.

**Footer:**
- Contact: analyze@[domain].com
- Links: Privacy | Terms (placeholders OK for MVP)

---

### 2. Analysis Results Page (Public - no login for free tier)

**Layout:**
```
[Back to Home]

Your AI Literacy Analysis
Analyzed: [Date]

────────────────────────────────

OVERALL SCORE: 5.2 / 10
LEVEL: Competent but Plateaued (Level 5)

You're doing well with practical application and technical 
understanding, but there are clear gaps in prompt mastery 
and critical evaluation holding you back.

────────────────────────────────

COMPETENCY BREAKDOWN:

[5 horizontal progress bars with scores]
Prompt Mastery:          4.8/10  ████████░░
Technical Understanding: 6.1/10  ████████████░░
Practical Application:   5.5/10  ███████████░░
Critical Evaluation:     4.2/10  ████████░░
Workflow Design:         5.0/10  ██████████░░

────────────────────────────────

[BLURRED/LOCKED SECTION - CSS blur filter]

YOUR PERSONALIZED IMPROVEMENT PLAN

🎯 Priority #1: Improve Prompt Mastery
   What I saw: [blurred text visible but unreadable]
   Try this: [blurred text]

🎯 Priority #2: Build Critical Evaluation
   [blurred text]

🎯 Priority #3: Strengthen Workflow Design
   [blurred text]

PRACTICE PROMPTS FOR YOUR USE CASES:
[blurred text]

YOUR 30-DAY PRACTICE PLAN:
[blurred text]

────────────────────────────────

Choose Your Path:

[Card 1]
📋 Full Improvement Plan
$10 one-time

Everything in email, PLUS:
• Specific techniques for your gaps
• Rewritten examples from your logs
• 30-day practice plan
→ Unlock now

[Card 2]
🚀 Performance Coaching
$100/month

Everything in plan, PLUS:
• Weekly coaching calls
• Direct message access
• Monthly re-analysis
• Certification at Level 7+
→ Start coaching

[Card 3]
📄 Email My Results
FREE

Get this score as PDF
Weekly improvement tips
→ Email me

────────────────────────────────

CARD BEHAVIORS:

Card 1 (Unlock $10):
- Clicks → Stripe checkout for $10 product
- After payment → Same page, improvement plan unblurred
- Add "Download PDF" button

Card 2 (Start Coaching $100):
- Clicks → Stripe checkout for $100/month subscription
- After payment → Create account → Redirect to coaching dashboard
- If haven't uploaded logs yet, prompt for upload

Card 3 (Email Results):
- Clicks → Shows email capture form
- Modal or inline form:
  "Enter your email to receive:
  ✓ Your score and competency breakdown (PDF)
  ✓ Weekly tips to improve your score
  ✓ Updates when we add new features
  
  [Email input]
  [Send My Results]
  
  No spam. Unsubscribe anytime."
- After submit → Save email to analyses table
- Send immediate email with free results PDF
- Show confirmation: "Check your inbox!"
- User can still click Card 1 or 2 after
```

After payment, same page but improvement plan unblurred + "Download PDF" button.

---

### 3. User Dashboard (Authenticated)

**For $10 purchasers:**
- Show their analysis
- Download PDF button
- "Upload new logs to track progress" CTA
- Upgrade to coaching offer

**For $100/mo subscribers:**
- Current analysis with date
- Upload new logs button (monthly re-analysis)
- Schedule coaching call (Calendly embed)
- Contact info for Slack/WhatsApp
- Progress chart (if multiple analyses)
- Certification status

**For all users:**
- Account settings (email, password)
- Billing (Stripe customer portal link)
- Delete account

---

### 4. Admin Panel (Authenticated - Admin Only)

**Dashboard:**
- Stats: Uploads today/week/month, Revenue, Conversion rate
- Recent uploads list

**Uploads Management:**
Table with:
- Upload date, Email, File name, Status (pending/complete)
- Tier (free/paid/coaching), Actions (Download, View, Delete)
- Filters: Status, Tier, Date range
- Search by email

**For each upload:**
- Download file button (serves from /uploads/{uuid}/)
- "Complete Analysis" form:
  - Text area for JSON results
  - Preview results
  - "Mark Complete" button
- Delete (removes DB record + file)

**Users Management:**
- List all users
- View their analyses
- Manually grant coaching access
- Delete users

**Contact Submissions:**
- List enterprise inquiries
- Mark as contacted/closed
- Notes field

---

## Technical Specifications

### Tech Stack
- **Backend:** Python Flask
- **Database:** PostgreSQL (or SQLite for MVP)
- **Frontend:** HTML/CSS (Tailwind) + vanilla JavaScript
- **Auth:** Flask-Login (email/password, bcrypt)
- **Payment:** Stripe Checkout + Customer Portal
- **File Storage:** Local disk (/uploads/)
- **Email:** Flask-Mail (Gmail SMTP)

### Database Schema

**users:**
```sql
id (primary key)
email (unique, not null)
password_hash
stripe_customer_id (nullable)
subscription_tier (free/gaps_report/coaching)
subscription_status (active/canceled/expired)
created_at
last_login
is_admin (boolean, default false)
```

**analyses:**
```sql
id (primary key)
user_id (foreign key, nullable for free tier)
email (for free tier without account)
upload_date
file_name
file_path (full path: /uploads/{uuid}/{filename})
file_size (bytes)
analysis_status (pending/processing/complete/error)
basic_results (JSON - free tier)
full_results (JSON - paid tier)
payment_status (free/paid)
payment_amount
stripe_payment_id
tier_purchased (free/gaps_report/coaching/enterprise)
```

**contact_submissions:**
```sql
id (primary key)
submitted_at
name
email
company
team_size
message
status (new/contacted/closed)
notes
```

### File Upload & Storage

**File Specifications:**
- Accept: .zip and .json files
- Max size: **500 MB** (covers ~2,000 conversations)
- Frontend validation before upload starts
- Backend enforcement: `app.config['MAX_CONTENT_LENGTH'] = 500 * 1024 * 1024`

**Storage Structure:**
```
/uploads/
  ├── {uuid-1}/
  │   └── conversations.zip
  ├── {uuid-2}/
  │   └── conversations.json
  └── ...
```

**Upload Flow:**
1. User selects file
2. **Frontend checks:** file size, extension
3. If >500 MB → Show power user modal (see below)
4. If valid → POST to /api/upload
5. Backend validates, generates UUID
6. Save to /uploads/{uuid}/{filename}
7. Create analysis record (status="pending")
8. Return analysis_id
9. Redirect to /analysis/{id}/results

**File Security:**
- Sanitize filenames
- Check MIME type (not just extension)
- Set directory permissions (not world-readable)
- Never expose /uploads/ directly
- All file access via authenticated endpoints

### Power User Modal (Files >500 MB)

**Trigger:** Frontend detects file.size > 500 MB

**Modal Content:**
```
🚀 Wow, You're a Power User!

Your ChatGPT export is [X] GB - that's impressive!

Our automated system currently handles files up to 500 MB.
For power users like you, let's do a personalized analysis.

Book a 15-minute call and we'll:
✓ Analyze your full conversation history
✓ Give you a detailed breakdown
✓ Discuss advanced optimization strategies
✓ No charge for the analysis

[Schedule Call Now] (Calendly link or embed)
[Or Email: analyze@domain.com]
```

**Implementation:**
- JavaScript check before upload starts
- Show modal instead of uploading
- Track analytics: "power_user_modal_shown"
- Backend safeguard: Return 413 if somehow bypassed

### Analysis Processing (MVP - Manual Workflow)

**Important:** Do NOT implement automated analysis. Build for manual workflow but architect for future automation.

**Manual Process:**
1. User uploads → File saved → Analysis record created (status="pending")
2. Admin sees pending in admin panel
3. Admin downloads file
4. **Admin runs Python analyzer locally** (separate tool, not part of web app)
5. Admin copies JSON results
6. Admin pastes into admin panel "Complete Analysis" form
7. Backend updates: basic_results, full_results, status="complete"
8. If paid tier, send email notification
9. User sees results on results page

**Future Architecture (Design Only, Don't Implement):**
Create `analysis_service.py` with stub functions:
```python
def process_analysis(analysis_id):
    """
    MVP: Admin triggers manually after pasting results.
    Future: Background job triggers automatically.
    """
    analysis = get_analysis_by_id(analysis_id)
    # Future: results = run_analyzer(analysis.file_path)
    return analysis

def run_analyzer(file_path):
    """
    Future: Run Python analyzer on file.
    Options: Subprocess, API call, or job queue.
    """
    # TODO: Implement when ready to automate
    pass
```

This allows adding automation later without refactoring.

### Stripe Integration

**Products (create in Stripe dashboard):**
1. "AI Gaps Report" - One-time $10
2. "AI Performance Coaching" - Monthly $100

**Checkout Flow:**
1. User clicks "Buy" → Create Stripe Checkout Session
2. Success URL: `/analysis/success?session_id={CHECKOUT_SESSION_ID}`
3. Cancel URL: `/analysis/results/{analysis_id}`
4. Redirect to Stripe hosted checkout
5. After payment:
   - Webhook receives `checkout.session.completed`
   - Create user account (email from Stripe)
   - Update analysis record
   - Unlock full report

**Webhooks:**
- `checkout.session.completed` - Create/update user, link payment
- `customer.subscription.deleted` - Update subscription_status
- `customer.subscription.updated` - Handle plan changes

**Customer Portal:**
- For coaching subscribers: Link to Stripe Customer Portal
- Allows updating payment, canceling subscription

### Authentication

**Registration:**
- Only happens after payment (no standalone signup)
- Use email from Stripe checkout
- Generate random password, email to user
- User can change in dashboard

**Login:**
- Email + password
- "Remember me" checkbox
- Password reset via email token

**Admin:**
- One admin account (create manually)
- is_admin flag in database

### Email Notifications

**Emails to send:**
1. **After $10 purchase:**
   - Subject: "Your AI Literacy Report is Ready"
   - Body: Login link, PDF attachment, summary
   
2. **After coaching signup:**
   - Subject: "Welcome to AI Performance Coaching"
   - Body: Dashboard link, schedule call info, contact details

3. **Monthly for coaches:**
   - Reminder to upload new logs

4. **Enterprise contact:**
   - Confirmation to submitter
   - Notification to admin

**Email Config (Gmail SMTP):**
```python
MAIL_SERVER = 'smtp.gmail.com'
MAIL_PORT = 587
MAIL_USE_TLS = True
MAIL_USERNAME = 'your-email@gmail.com'
MAIL_PASSWORD = 'app-specific-password'
```

---

## UI/UX Requirements

### Design
- Clean, professional, minimal
- Primary color: Blue (#2563eb)
- Tailwind CSS for all styling
- Mobile-first responsive
- System font stack (no custom fonts)

### Key Components

**Upload Form:**
- Drag & drop area
- Browse button
- Upload progress bar
- File name display when selected
- Loading spinner during analysis
- Error messages

**Pricing Cards:**
- Grid layout (1 col mobile, 3-4 desktop)
- Highlight "Coaching" as most popular
- Clear CTA buttons
- Badge for "Limited to 10 clients"

**Results Display:**
- Clear hierarchy
- Horizontal progress bars (CSS, not images)
- Blur effect on locked content: `filter: blur(8px);`
- Sticky CTA button

**Loading States:**
- "Analyzing your [X] conversations..."
- Progress spinner
- Fun facts during wait

**Error Handling:**
- Invalid file format
- File too large
- Analysis failed
- Payment failed
- Clear retry/back actions

### Mobile Responsive
- Stack cards vertically
- Hamburger menu
- Touch-friendly buttons (min 44px)
- Upload via file picker
- Full page scrollable

---

## Content to Include

### Score Interpretation
```
UNDERSTANDING YOUR SCORES:

Overall Score (1-10):
1-3: Danger Zone - Basic usage, significant gaps
4-6: Competent - Regular user but plateaued
7-8: Advanced - Sophisticated techniques
9-10: Expert - Mastery level

5 Competencies:
1. Prompt Mastery (40% weight) - Prompt architecture
2. Technical Understanding (15%) - AI capabilities/limits
3. Practical Application (20%) - Workflow integration
4. Critical Evaluation (15%) - Validation practices
5. Workflow Design (10%) - Repeatable processes
```

---

## Development Priorities

### Phase 1 (Week 1) - Core MVP
- [ ] Landing page with upload
- [ ] File upload to /uploads/
- [ ] Stripe checkout for $10
- [ ] Manual analysis workflow (admin panel)
- [ ] Results page (free + paid versions)
- [ ] Basic admin panel

### Phase 2 (Week 2) - User Accounts
- [ ] Registration (post-payment)
- [ ] Login/logout
- [ ] User dashboard
- [ ] Password reset
- [ ] Email notifications

### Phase 3 (Week 2-3) - Coaching Tier
- [ ] $100/mo subscription checkout
- [ ] Coaching dashboard
- [ ] Calendly integration
- [ ] Monthly re-analysis
- [ ] Subscription management

### Phase 4 (Week 3-4) - Polish
- [ ] Contact form for enterprise
- [ ] FAQ section
- [ ] PDF generation
- [ ] Google Analytics
- [ ] Mobile optimization

---

## Configuration

### Environment Variables
```
FLASK_SECRET_KEY=<random_string>
DATABASE_URL=<postgres_url>
STRIPE_PUBLISHABLE_KEY=<pk_test_...>
STRIPE_SECRET_KEY=<sk_test_...>
STRIPE_WEBHOOK_SECRET=<whsec_...>
MAIL_SERVER=smtp.gmail.com
MAIL_PORT=587
MAIL_USERNAME=<email>
MAIL_PASSWORD=<app_password>
ADMIN_EMAIL=<your_email>
```

---

## Testing Checklist

Before launch:
- [ ] Upload ChatGPT export (test with real file)
- [ ] See free score
- [ ] Stripe checkout works (test mode)
- [ ] Payment creates account
- [ ] Full report unlocks
- [ ] Admin can paste results
- [ ] Email sent after payment
- [ ] Mobile responsive
- [ ] Contact form works
- [ ] Large file modal appears
- [ ] All error cases handled

---

## What NOT to Build (Yet)

- Automated analysis processing
- Background job queues
- User profiles with photos
- Social features
- Blog/content
- Multiple languages
- Mobile app
- Browser extension
- Real-time chat
- Complex analytics
- API for third parties
- White-label

Keep it simple. Manual workflow is fine. Ship and learn.

---

## Success Criteria

MVP is successful when:
1. User can upload and see free score
2. User can pay $10 and unlock report
3. Admin can manually add results
4. Whole flow takes <5 minutes
5. Works on mobile and desktop
6. Payments work reliably

Everything else is iteration.

---

## Notes for Replit Agent

- **Start with landing page + upload**
- **Then add Stripe checkout**
- **Then admin panel for manual results**
- Build incrementally, test each piece
- Use Tailwind for all styling
- Keep code clean and commented
- Environment variables for secrets
- Make content easy to update later
- **Prioritize working over pretty**
- Mobile-first design

The goal is a working MVP in 1-2 weeks, not a perfect product.
