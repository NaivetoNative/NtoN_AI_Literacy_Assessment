# Landing Page Specification (Updated)

## Core Offering
**Service:** AI Literacy Analysis through ChatGPT conversation log analysis
**Free Hook:** Upload logs → Get basic score (no payment required)
**Paid Conversion:** Pay $10 to unlock full improvement plan

## Pricing Structure

### Free Tier: Basic Score
- Upload ChatGPT logs (free, no email required)
- Overall AI literacy score (1-10)
- Level classification (Danger Zone / Competent / Advanced / Expert)
- 5 competency scores with brief explanations
- Blurred improvement plan (visible but unreadable)
- **Purpose:** Lead gen + dataset growth + conversion funnel

### Tier 1: AI Gaps Report - $10
- Everything in Free tier, PLUS:
- Full 1-page personalized improvement plan (unlocked)
- Specific techniques for YOUR gaps
- Rewritten examples from YOUR actual logs
- 30-day structured practice plan
- Delivered instantly after payment

### Tier 2: AI Performance Coaching - $100/month
- Everything in Gaps Report, PLUS:
- Monthly re-analysis (track your improvement)
- 30-minute weekly coaching calls
- Direct message access for prompt reviews (Slack/WhatsApp)
- Custom workflow templates
- Official certification when you reach Level 7+
- Limited to 10 clients

### Tier 3: Team Assessment - Custom Pricing
- Assess your entire team's AI capability
- Aggregate team dashboard
- Identify champions and gaps
- Custom training recommendations
- Contact form for quote

## Page Requirements

### Hero Section
**Headline:** "You're Using ChatGPT Wrong"
**Subheadline:** "(I can prove it with your own conversation history)"

**Key Stats to Display:**
- Dynamic counter: "2,300+ conversations analyzed" (updates manually)
- "90% of users stuck at Level 4-5 when they could be at Level 7+"
- "The difference? About 15 hours per week of productivity"

**Primary CTA:**
- Large, prominent upload form
- "Upload your ChatGPT export to get your free score"
- Drag & drop or browse button
- No email required, no payment required
- Shows progress bar during upload

### ChatGPT Export Instructions (Expandable)
```
How to Export Your ChatGPT History:

1. Go to chat.openai.com
2. Click your profile icon (bottom left)
3. Settings → Data controls
4. Click "Export data" → "Confirm export"
5. Wait for email (usually 5-10 minutes)
6. Click "Download" in the email
7. Upload the .zip file here

Note: The export includes ALL your conversations.
```

### How It Works Section
1. **Upload** your ChatGPT history (free)
2. **See** your AI literacy score instantly  
3. **Upgrade** to get your personalized improvement plan ($10)

### What You'll Discover (Free Tier)
✓ Your overall AI literacy score (1-10)
✓ Breakdown across 5 key competencies
✓ Your level: Danger Zone / Competent / Advanced / Expert
✓ How you compare to 2,300+ other users

**Then:** "Want to know HOW to improve? Unlock your improvement plan for $10"

### Pricing Section
**Display 4 cards:**

**Card 1: Free Score (Emphasized as "Start Here")**
- Upload & analyze (no payment)
- Overall score + 5 competencies
- Level classification
- Brief summary
- [Upload form above handles this]

**Card 2: AI Gaps Report - $10**
- Everything in Free Score, PLUS:
- Full improvement plan
- Specific techniques for your gaps
- Rewritten examples from your logs
- 30-day practice plan
- [Unlock After Free Score]

**Card 3: AI Performance Coaching - $100/month**
- Everything in Gaps Report, PLUS:
- Monthly re-analysis
- Weekly 30-min coaching calls
- Direct access (Slack/WhatsApp)
- Custom workflows
- Certification at Level 7+
- [Start Coaching]
- Badge: "Limited to 10 clients"

**Card 4: Team Assessment - Custom**
- Assess entire team
- Team dashboard
- Identify champions & gaps
- Training recommendations
- Volume pricing
- [Contact for Pricing]

**Note Below Pricing:** "Prices increase as our dataset grows. Lock in current rate now."

### Trust Indicators Section
- "Already analyzed 2,300+ conversations"
- "Your data is deleted after analysis"
- "Only anonymous patterns retained for algorithm improvement"
- "2,347 people analyzed this week" (dynamic counter)

### FAQ Section
**Required questions:**

**Q: Is my data safe?**
A: Your logs are analyzed and immediately deleted. We only keep aggregated insights (like average prompt length, conversation frequency) to improve our scoring algorithm. Your actual conversations are never stored.

**Q: Can't I just ask ChatGPT to analyze my logs?**
A: You could, but it won't tell you what you don't know to ask. My analysis framework comes from patterns discovered across 2,300+ real conversations.

**Q: What if I'm already advanced?**
A: Great! You'll either get validation or discover blind spots. Many Level 7+ users are surprised by what they're missing.

**Q: How long does analysis take?**
A: The free score appears in 30-60 seconds. The full improvement plan is unlocked instantly when you pay $10.

**Q: How accurate is this?**
A: The scoring framework is based on patterns from 2,300+ real ChatGPT conversations and validated against established AI literacy research.

**Q: What if my export is larger than 500 MB?**
A: That means you're a power user! (Most exports are 10-100 MB). Our automated system handles up to 500 MB. For larger exports, we'll do a personalized analysis. Book a quick call and we'll get you taken care of - no extra charge.

**Q: Can I analyze logs from Claude/Gemini/other AI tools?**
A: Currently only ChatGPT is supported. Other platforms coming soon.

## Technical Requirements

### File Upload
- Accept: .zip and .json files
- Max file size: **500 MB** (covers ~2,000 conversations)
- Frontend validation BEFORE upload starts
- Upload progress bar for large files
- "Analyzing..." spinner after upload

### Power User Flow (>500 MB)
**When user selects file >500 MB:**
- Block upload at frontend
- Show modal:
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
  
  [Schedule Call Now]
  [Or Email: analyze@domain.com]
  ```
- Link to Calendly scheduling page
- Track analytics event: "power_user_modal_shown"

### Payment Integration
- Stripe Checkout (hosted)
- Two products:
  1. "AI Gaps Report" - $10 one-time
  2. "AI Performance Coaching" - $100 monthly subscription
- No custom checkout page needed
- After payment → Create account → Unlock results

### Results Page Flow
**Free tier (no payment):**
- Show overall score
- Show 5 competency scores with bars
- Show brief summary
- **Display blurred improvement plan section** (CSS: filter: blur(8px))
- Large CTA: "Unlock Your Improvement Plan - $10"

**Paid tier (after payment):**
- Same page, but improvement plan unblurred
- Add "Download PDF" button
- Show "You have full access" badge

### Form Fields
**For free upload:**
- File upload only (no email required)

**After clicking "Unlock $10":**
- Stripe collects email during checkout
- No additional form needed

**For coaching tier:**
- Stripe collects email
- Redirect to dashboard after payment

**For enterprise contact:**
- Name, Email, Company, Team Size, Message

### Analytics
- Track: Uploads, Free score views, "Unlock" clicks, Payments
- Key metric: Conversion rate (uploads → paid)
- Track power user modal appearances
- Google Analytics 4

## Design Guidelines
- Clean, professional, trustworthy
- Not overly technical or intimidating
- Focus on value, not process
- Mobile responsive (mobile-first)
- Tailwind CSS for all styling
- Primary color: Blue (#2563eb)
- System fonts (no custom fonts)

## Dynamic Elements
**Conversation counter:** 
- Update manually daily
- Display as: "2,347+ conversations analyzed this week"
- Easy to edit (config or admin panel)

**Pricing note:**
- "Prices increase as our dataset grows"
- Creates urgency without being pushy

## Legal Requirements (Minimal for MVP)
- Basic terms: "By uploading, you confirm you own this data"
- Privacy: "Data deleted after analysis. Only anonymous patterns retained."
- Simple, one-paragraph statements - no complex legal docs needed yet

## Success Metrics (Week 1)
- 50+ uploads (free tier)
- 20% conversion rate (free → $10 paid)
- 10+ paid reports sold
- 1-2 coaching signups
- <5% error rate on uploads

## Mobile Optimization
- Single column layout
- Large touch targets (min 44px)
- Upload works via mobile file picker
- Pricing cards stack vertically
- Progress bars clearly visible
- Results page fully scrollable

## Not Needed for MVP
- User profiles/avatars
- Social login
- Email sequences (beyond payment confirmation)
- Leaderboard
- Certification badges (just mention in coaching tier)
- Progress tracking over time
- Referral program
- Blog/content section
- Complex terms/privacy pages

---

## Summary for Developer

Build a simple landing page that:

1. **Explains value clearly** (you're using ChatGPT wrong, I can prove it)
2. **Accepts free uploads** (lead gen + dataset growth)
3. **Shows basic results for free** (conversion funnel)
4. **Gates full report behind $10** (blur effect creates curiosity)
5. **Processes payments via Stripe** (hosted checkout, no custom page)
6. **Handles power users gracefully** (>500 MB → scheduling modal)

Everything else (automation, email sequences, advanced features) can be handled manually initially.

**The key insight:** Free upload removes all friction. Seeing their score creates desire. $10 to unlock feels tiny. This maximizes conversions while building dataset.
