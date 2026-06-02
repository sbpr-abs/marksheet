# Modak — The Complete Beginner's Marketing Guide
## From Zero to Running Campaigns (Step-by-Step for Non-Marketers)

---

## What This Guide Is

You are a team of builders, not marketers. You have built a beautiful app (Modak — mythology stories for kids). You have also somehow already created professional-grade marketing materials. But you don't know **what order to do things in**, **what the words mean**, or **how to actually start**.

This guide removes all of that confusion. We will tell you:
- What to do this week
- What to do next week
- The exact words to copy-paste
- How much money you need
- When to spend it and when not to

> **Golden Rule:** Marketing is not magic. It is a series of small experiments. You try something small, measure if it worked, and do more of what worked. That is all.

---

## PART 1: Understand What You Already Have

Before we spend a single rupee, let's catalog your assets. You already have everything you need.

### Your Existing Marketing Arsenal

| # | File You Own | What It Is | When You Will Use It |
|---|-------------|-----------|---------------------|
| 1 | `modak Instagram Content Playbook.md` | 6 types of Reels, carousels, static posts, captions, hashtags, Stories sequences, monthly calendar | **Week 1-2:** Start posting every day |
| 2 | `modak Influencer Marketing Campaign Ideas.md` | 10 complete campaign concepts with scripts, angles, commission structures, hooks | **Week 3-4:** Reach out to influencers |
| 3 | `modak Paid Video Ad Scripts.md` | 7 ready-to-shoot video ads with production notes, A/B test matrix, checklist | **Week 5-6:** Start paid ads |
| 4 | `influencer-collaboration-plan.md` | Database of 1000+ influencers, tier pricing, 90-day playbook, DM/email templates, UTM tracking | **Week 3-6:** Influencer outreach |
| 5 | `modak Veo3 Flow Video Prompts.md` | 15 AI video generation prompts with exact copy-paste text for Veo3/Flow | **Week 1-2:** Generate video clips for ads & Reels |
| 6 | `modak Character Generation Prompts.md` | Character reference images + consistency rules for AI video generation | **Week 1:** Create your visual cast |
| 7 | `marketing.yaml` | Full database of influencer profiles with contact info and stats | **Week 3:** Use for outreach |
| 8 | `instagram-automation-guide.md` | Step-by-step to automate Instagram posting | **Week 4:** Once posting is consistent |

**What this means:** You are not starting from scratch. You are starting from **90% done**. You just need someone to tell you which button to press first.

---

## PART 2: Marketing Explained for Non-Marketers

### The Simple Funnel

A "funnel" is just the path a person takes from not knowing you exist to paying you money.

```
    [Nobody knows Modak]
           |
           v
    [Sees your Reel / Ad]     <--- This is AWARENESS
           |
           v
    [Installs the app]         <--- This is ACQUISITION
           |
           v
    [Listens to first story]   <--- This is ACTIVATION
           |
           v
    [Listens to 3+ stories]    <--- This is ENGAGEMENT
           |
           v
    [Starts free trial]        <--- This is the TRIAL
           |
           v
    [Pays for subscription]    <--- This is REVENUE
```

**Your job:** Make each step as easy and obvious as possible.

### Key Terms You Will See

| Term | What It Actually Means | Why You Care |
|------|----------------------|-------------|
| **CPI** (Cost Per Install) | How much you paid in ads to get one person to download the app | Lower is better. Under ₹100 is great. Under ₹200 is okay. Over ₹300 means fix your ad. |
| **CPA** (Cost Per Acquisition) | How much you paid to get one PAYING customer | Lower is better. Under ₹400 is healthy for a subscription app. |
| **CPC** (Cost Per Click) | How much you paid for someone to tap your ad | Under ₹5 is good for Instagram. |
| **CTR** (Click-Through Rate) | % of people who saw your ad and clicked it | Above 1.5% is good. Below 0.5% means your ad is boring. |
| **Engagement Rate** | % of people who liked/commented/shared your post | Above 3% is strong. Below 1% means the content didn't land. |
| **UTM** | A tracking code you add to links so you know WHERE clicks came from | Essential. Without this, you will not know which influencer or ad worked. |
| **A/B Test** | Showing two versions of something to see which performs better | Always test. Never guess. |
| **Hook** | The first 3 seconds of a video that makes someone stop scrolling | This is 80% of whether your video works. |
| **CTA** (Call to Action) | The phrase at the end that tells people what to do next | "Link in bio." "Download now." "Swipe up." |
| **Organic** | Content you post for free on your own page | Free but slow. Builds trust over time. |
| **Paid** | Ads you pay money to show to people | Costs money but fast. You can reach 10,000 people in one day. |
| **UGC** (User Generated Content) | Content your USERS make (e.g., a parent posts their kid using Modak) | The most trustworthy marketing. People trust other people more than brands. |

---

## PART 3: The 12-Week Marketing Roadmap

### Before You Start (Pre-Week 1 Checklist)

Do these 5 things before anything else. They take 2-3 days total.

#### ✅ 1. Fix Your App Store Page

When someone taps your ad, they land on your Play Store or App Store page. If it's ugly, they will leave. This is called your "landing page" — the page that "lands" the click.

**What to change:**
- **Screenshots:** Replace boring app screenshots with lifestyle images. Show a parent and child on a couch. Show the calm child listening. Add text overlays to the screenshots: *"Calm bedtime stories that teach values."*
- **Description first line:** This is what people read first. Make it emotional.
  - *Bad:* "Modak is an app for mythology stories."
  - *Good:* "The only story app that calms your child to sleep while teaching values from Indian mythology. 3 free stories. No credit card."

#### ✅ 2. Set Up Tracking

You MUST know where every download comes from. Otherwise you will burn money.

**Use ONE of these (free or cheap):**
- **Firebase + Google Analytics** (Free. Good enough to start.)
- **AppsFlyer** (Paid but more detailed. Use when you hit ₹50K/month ad spend.)

**Events to track inside the app:**
1. `app_opened` (they opened the app)
2. `story_started` (they tapped a story)
3. `story_completed` (they finished a story)
4. `trial_started` (they started the free trial)
5. `subscription_purchased` (they paid you)
6. `night_streak_3` (they used Modak 3 nights in a row — this predicts they'll stay)

**How:** Ask your developer to "fire events" at these moments. Show them this list.

#### ✅ 3. Create Your Instagram Business Account

1. Open Instagram app on your phone
2. Go to Profile → Menu (three lines) → Settings → Account type
3. Switch to **Professional Account** → Choose **Creator**
4. Fill in your bio:
   ```
   🪔 Mythology stories that calm & teach
   📖 3 free stories. No credit card.
   👇 Download for bedtime peace tonight
   [Link in bio button]
   ```
5. Add link button: `modak.app` or your app store link
6. Save.

#### ✅ 4. Set Up a Simple Link Tracker

Every link you share must have a tracking code. This is called a **UTM**.

**Template:**
```
https://play.google.com/store/apps/details?id=YOUR.APP.ID
  &referrer=utm_source%3DInstagram%26utm_medium%3Dreel%26utm_campaign%3Dweek1%26utm_content%3Dbedtime_war
```

**How to read this:**
- `utm_source=Instagram` = This link was shared on Instagram
- `utm_medium=reel` = It was in a Reel (not a Story or post)
- `utm_campaign=week1` = This was our Week 1 campaign
- `utm_content=bedtime_war` = This was the "Bedtime Was War" video

**Free tool to build these:** Go to `https://ga-dev-tools.google/ga4/campaign-url-builder/`

#### ✅ 5. Decide Your Budget

| Stage | Budget | What It Buys | When |
|-------|--------|-------------|------|
| **Stage 1: Organic** | ₹0 | Your own posts + reaching out to nano influencers for free | Week 1-3 |
| **Stage 2: Micro-Influencers** | ₹15,000-30,000 | 5-10 small influencers posting about you | Week 3-6 |
| **Stage 3: Paid Ads** | ₹30,000-50,000/month | Instagram/Facebook ads targeting parents | Week 5-12 |
| **Stage 4: Scale** | ₹50,000+/month | Double what worked, kill what didn't | Month 3+ |

**Minimum to start meaningfully:** ₹15,000 total for the first month. You can do a LOT with ₹0 if you're willing to do the work yourself.

---

### WEEK 1: Create & Post Your First Content

**Goal:** Get your Instagram page alive. Post once per day. Learn what feels right.

#### Day 1-2: Create Your Visual Identity

You already have character generation prompts. Use them. Here's the exact workflow:

**Step 1:** Go to an AI image generator (Midjourney, DALL-E 3, or Ideogram).

**Step 2:** Copy-paste ONE character prompt from `modak Character Generation Prompts.md`. Start with the MOTHER (Meera):
```
Photo-realistic portrait of a 29-year-old Indian woman, warm olive skin,
dark brown eyes with slight natural dark circles, wavy dark brown hair
pulled loosely into a low bun with a few strands escaping at temples.
Wearing a soft mustard-yellow cotton kurti with 3/4 sleeves.
No jewelry except small simple silver studs. No makeup except faint lip tint.
Expression: neutral, tired but kind. Looking directly at camera.
Standing against a flat warm gray studio backdrop.
Soft natural window light from the left. Shallow depth of field.
No text. No logos. No patterns in background. Clean, minimal, casting-photo style.
```

**Step 3:** Save the best image. This is your "reference." You will use this same face in all future AI videos.

**Step 4:** Generate the daughter (Ananya) and father (Arjun) the same way.

#### Day 3-4: Generate Your First Video Clips

**Option A: AI Video (No Camera Needed)**
- Go to Veo 3, Flow, or Kling AI
- Use prompts from `modak Veo3 Flow Video Prompts.md`
- Start with **CLIP 02: The Stillness** — it's the easiest:
```
Close-up of a 5-year-old Indian child lying on their side on a bed,
face illuminated by soft blue-white tablet screen glow.
The child's eyes are wide, calm, completely absorbed.
Half-smile forming. Soft blanket draped over one shoulder.
Room is dark except for the tablet and a single warm night-light in the corner.
Dust motes drift slowly through a shaft of light. Very slow camera drift
forward, almost imperceptible. Dreamlike, peaceful, hypnotic stillness.
The child barely blinks. Smooth, continuous motion. No sharp camera moves.
Film grain texture. Warm undertones despite the cool screen glow.
No text. No logos. Intimate documentary realism.
```

**Option B: Phone Video (More Authentic)**
- Ask a friend with kids to film their child listening to a Modak story
- Film for 15 seconds. The goal: calm child, peaceful moment
- Add text overlays in CapCut (free app) or Instagram's built-in editor

#### Day 5-7: Post Every Day

Use the **Instagram Content Playbook** you already have. Here's your Week 1 schedule:

| Day | What to Post | From Your Playbook |
|-----|-------------|-------------------|
| **Monday** | Reel: "Bedtime Was War" transformation | Reel Type 1 — use the exact script |
| **Tuesday** | Story Poll: "Bedtime: peaceful or war zone?" | Stories CTA Sequence |
| **Wednesday** | Carousel: "One Story, Seven Lessons" | Carousel Post 1 — screenshot the slides |
| **Thursday** | Reel: "I Don't Remember the Ramayana" | Reel Type 2 — confessional style |
| **Friday** | Static Post: Quote Card | Static Post 1 — use the exact quote |
| **Saturday** | Reel: "Ask My Kid: Hanuman Edition" | Reel Type 3 — quiz format |
| **Sunday** | Story of the Week teaser | Stories Series: Day 1 |

**How to post a Reel:**
1. Open Instagram → Tap (+) → Select REEL
2. Upload your video
3. Copy-paste the EXACT caption from the playbook
4. Copy-paste the EXACT hashtags from the playbook
5. Post at **8 PM** (when parents are putting kids to bed and scrolling)

**Copy-paste the caption exactly.** Do not rewrite it. It was written by professionals.

---

### WEEK 2: Build Community & Learn

**Goal:** Respond to every comment. Study what people say. Join parenting conversations.

#### Every Day This Week (30 Minutes)

**Morning (15 min):**
1. Open Instagram
2. Search hashtag: `#parentinghacks`
3. Open the first 10 posts
4. Leave a GENUINE comment on each. Not "Nice post." Something real:
   - "This is so real. Bedtime negotiation is my cardio too."
   - "Saving this for when my sister visits with her twins."
   - "Have you tried storytelling apps? Changed our nights completely."

**Evening (15 min):**
1. Check your own posts
2. Reply to EVERY comment with a full sentence
3. If someone DMs you, reply within 2 hours

#### Weekend: Analyze Your First Week

Go to your Instagram profile → Menu → Insights. Look at:

| Metric | Where to Find | What It Means | Good Number |
|--------|--------------|--------------|------------|
| Reach | Insights → Reels → Select Reel | How many people SAW it | 200+ is good for a new account |
| Plays | Insights → Reels → Select Reel | How many clicked PLAY | Should be close to Reach |
| Likes | On the post itself | Simple engagement | 10+ is a start |
| Comments | On the post itself | Real engagement | Any comment is gold. Reply to all. |
| Shares | Insights → Reels | People sent it to someone | 1+ share means it resonated |
| Saves | Insights → Reels | People saved for later | High saves = highly valuable content |

**If your "Bedtime Was War" reel got more saves than others:** That pain point is your winner. Make more like it.

---

### WEEK 3: Launch Influencer Outreach (Nano & Micro)

**Goal:** Get 5-10 small influencers to talk about Modak for free or very cheap.

#### What Is an Influencer Tier?

| Tier | Followers | Cost | What They Do |
|------|----------|------|-------------|
| **Nano** | < 5,000 | FREE (barter) | Post in mom WhatsApp groups, make honest Reels |
| **Micro** | 5K-50K | ₹5,000-25,000/post | Dedicated Reels, 7-day challenges |
| **Mid** | 50K-200K | ₹25,000-75,000/post | Campaign anchors, brand credibility |
| **Macro** | 200K-1M | ₹75,000-2.5L/post | Mass awareness |
| **Mega** | 1M+ | ₹3L-15L/post | Viral reach |

**Start with Nano and Micro only.** They have higher engagement and cost almost nothing.

#### Step 1: Pick Your Targets

You have `marketing.yaml` with 1000+ influencers. Open it. Search for these:

**From your pre-read list, good nano/micro targets:**
- `@bizzy.as.a.baby` (8,200 followers, 6.1% engagement — EXCELLENT)
- `@our_fairytale_life` (2,700 followers)
- `@vinitha_parthiban` (33.4K)
- `@newfangled_with_prem` (21K)
- `@thetoddlertoys` (24.5K)
- `@momandbabytales` (31.2K)

**How to vet them:**
1. Open their Instagram profile
2. Check if their last post was within 7 days (active = good)
3. Check comments: Are they real people or bots? (Real = specific responses)
4. Check bio: Do they have an email or "DM for collabs"?

#### Step 2: Send the DM (Copy-Paste Ready)

**For Nano influencers (<5K followers):**
```
Hi [Name]!

I’m [Your Name] from Modak — an app with mythology bedtime stories 
for kids 3-10.

I’ve been following your content and love how real you are about 
[specific thing: “bedtime struggles” / “toddler activities”]. 
Your audience is exactly the parents we built for.

We’re inviting a small group of parenting creators to try Modak 
free for a year and share an honest review. No script — just 
your real experience with your child.

Would you be interested? I can send the app link right away.

Thanks!
[Your Name]
```

**For Micro influencers (5K-50K followers):**
```
Hi [Name],

I’m [Your Name], founder of Modak — a storytelling app for kids 
that turns Indian mythology into calm bedtime stories.

I’ve been following your Reels on [topic] and your community's 
trust in you is really powerful. We’re launching a “7 Sacred Nights” 
campaign where parenting creators try Modak with their child for 
a week and share the real bedtime transformation.

We’d love to offer:
• Free lifetime Modak premium for your family
• ₹5,000 honorarium for one honest Reel
• Your unique referral code for followers

No script required — your voice, your home, your real experience.

Can I send you the brief?

Best,
[Your Name]
[Your Email]
```

**How many to send:** 20 DMs per day for 5 days = 100 DMs. Expect 10-15 replies. That's your first batch.

#### Step 3: When They Say Yes

Send them:
1. A unique referral code (e.g., `MODAKNISHA` for influencer @nishaparents)
2. A brief with ONE campaign idea from your `Influencer Marketing Campaign Ideas.md`
3. The exact video script from `Paid Video Ad Scripts.md` (they can adapt it)
4. Clear instructions: "Post within 7 days. Tag @modak. Use hashtag #modak."

**The brief should be one page.** Not 10 pages. Influencers are busy.

---

### WEEK 4: Run Your First Micro-Influencer Campaign

**Goal:** Get 3-5 influencers to post. Measure what happens.

#### What Happens When They Post

1. **Their followers see the Reel**
2. **Some tap the link in bio or use the code**
3. **They install the app**
4. **You track the install back to that influencer**

#### How to Track

**For each influencer, create a custom link:**
```
https://play.google.com/store/apps/details?id=in.modak.app
  &referrer=utm_source%3DInstagram%26utm_medium%3Dreel%26utm_campaign%3Dinfluencer%26utm_content%3D[influencer_handle]
```

Example for `@bizzy.as.a.baby`:
```
...&utm_content%3Dbizzy.as.a.baby
```

**Give them their unique link in the brief.**

#### How to Measure Success

After each post goes live, wait 48 hours then check:

| What to Check | How | Target |
|--------------|-----|--------|
| Views on their Reel | Ask them to screenshot Insights | 5,000+ for micro |
| Link clicks | Check your URL shortener or Firebase | 50+ is good |
| App installs | Firebase dashboard | Calculate CPI: total paid / installs |
| Engagement on post | Likes + comments / followers x 100 | Above 3% = they have a real audience |

**Rule:** If an influencer's post drove installs at under ₹200 CPI, book them again. If over ₹500 CPI, thank them and move on.

---

### WEEK 5-6: Launch Your First Paid Ads

**Goal:** Spend a small amount of money very carefully. Learn what works.

#### Before You Run Ads

You need:
- ✅ Instagram Business Account (done in Week 1)
- ✅ Facebook Business Manager account (free, create at business.facebook.com)
- ✅ A credit/debit card
- ✅ Your best-performing Reel OR one of the video ads from `Paid Video Ad Scripts.md`
- ✅ ₹5,000-10,000 for testing

#### Facebook Ads Manager: The Absolute Basics

1. Go to `business.facebook.com`
2. Click "Create Ad"
3. Choose Objective: **"App Promotion"** (or "Engagement" if App Promotion isn't available)
4. Name your campaign: `Modak_Test_Week5`
5. Set budget: **₹500/day** (so ₹3,500/week)
6. Audience:
   - Location: India
   - Age: 25-40
   - Gender: All
   - Detailed Targeting:
     - Parents (All)
     - Interested in: Bedtime stories, Parenting, Indian mythology, Children's books, Montessori
7. Placements: **Instagram Reels only** (for now)
8. Upload your video ad
9. Add text overlay: "First 3 stories free. No credit card."
10. Add CTA button: "Download"
11. Add UTM tracking to your app store link
12. Publish

#### Which Ad to Start With

From your `Paid Video Ad Scripts.md`, start with **Ad 1: "Bedtime War"** or **Ad 5: "The Quiz Ad"** — these have the strongest hooks.

If you cannot film the ad yet, use the AI-generated clips from `Veo3 Flow Video Prompts.md`:
- CLIP 01 (The Hand-Off) + CLIP 02 (The Stillness) + CLIP 03 (The Exhale)
- Add text overlays in CapCut
- Add voiceover using your phone or AI text-to-speech

#### What to Watch in the First 48 Hours

| Metric | Where | Good | Bad |
|--------|-------|------|-----|
| CTR (Link Click-Through Rate) | Ads Manager | >1.5% | <0.8% |
| CPC (Cost Per Click) | Ads Manager | <₹10 | >₹25 |
| CPI (Cost Per Install) | AppsFlyer/Firebase | <₹150 | >₹300 |
| Thumbstop Ratio | Ads Manager | >25% | <15% |

**Thumbstop Ratio = % of people who watched 3 seconds / % who saw it at all**
If thumbstop is low, your first 3 seconds are boring. Fix the hook.

**If an ad is performing badly after 48 hours:**
- Pause it
- Change ONLY the first 3 seconds (the hook)
- Relaunch

**If an ad is performing well:**
- Increase budget by 20% every 2 days
- Do NOT increase by 10x suddenly — the algorithm will break

---

### WEEK 7-8: Optimize & Double Down

**Goal:** Kill what didn't work. Do more of what did.

#### The Optimization Meeting (1 Hour)

Gather these numbers for everything you did in Weeks 1-6:

| Channel | Posts/Ads | Total Spend | Installs | CPI | Top Performer |
|---------|-----------|-------------|----------|-----|--------------|
| Your own Reels | 14 | ₹0 | [ # ] | ₹0 | Which got most saves? |
| Nano influencers | 5 | ₹0 | [ # ] | ₹0 | Which drove most installs? |
| Micro influencers | 3 | ₹15,000 | [ # ] | [ ₹ ] | Which had best engagement? |
| Paid ads | 2-3 | ₹7,000 | [ # ] | [ ₹ ] | Which video had best CTR? |

**Decisions:**
- If one influencer crushed it (low CPI, high engagement): Book them for 3 more posts
- If one Reel got 100+ saves: Make 3 more just like it
- If one ad video worked: Spend 80% of budget on that video
- If something cost over ₹300 CPI: Kill it forever

#### Launch Campaign 2

From `Influencer Marketing Campaign Ideas.md`, your best follow-ups are:

**If "Bedtime War" worked:** Launch **Campaign 5: "20 Minutes to Breathe"** — same audience, different angle.

**If "I Forgot the Ramayana" got shares:** Launch **Campaign 2** in full. This means parents care about culture guilt. Lean into it.

**If "My Kid Said Dharma" performed well:** Launch **Campaign 10**. The quiz/comedy angle is your viral format.

---

### WEEK 9-12: Scale What Works

**Goal:** Turn a working system into a machine.

#### Scale Checklist

**Content:**
- [ ] Post 1 Reel per day (use your Content Playbook — you have 6 types, cycle through)
- [ ] Post 3-5 Stories per day (morning, afternoon, evening, night)
- [ ] Repost UGC from influencers and real users weekly

**Influencers:**
- [ ] Re-book top 5 performers as "brand ambassadors" (3-month retainers)
- [ ] Reach out to 10 new micro-influencers per week
- [ ] Launch a "Story Circle" live session (Campaign 9) once you have 1,000+ users

**Paid Ads:**
- [ ] Increase budget to ₹30,000-50,000/month
- [ ] Launch retargeting ads (show ads to people who installed but didn't start trial)
- [ ] A/B test 3 video hooks every week

**Community:**
- [ ] Start a WhatsApp group for "Modak Parent Circle"
- [ ] Send weekly "Story of the Week" emails to users
- [ ] Reply to every review on Play Store/App Store

---

## PART 4: Templates You Can Copy-Paste Right Now

### Influencer Brief Template (One Page)

```
MODAK — INFLUENCER BRIEF
Campaign: [Campaign Name, e.g., "7 Sacred Nights"]
Creator: [@handle]
Deliverables: 1 Instagram Reel + 3 Stories
Deadline: [Date]

WHAT WE NEED:
• Film your REAL bedtime routine with your child using Modak
• Show the before (chaos) and after (calm) in the same video
• Use your natural voice. No script needed. Be honest.
• Include your unique code: [CODE] for 10% off
• Tag @modak and use #modak #7sacrednights

WHAT WE PROVIDE:
• Free lifetime Modak premium
• ₹[amount] honorarium
• Your custom tracking link: [LINK]

CONTENT ANGLE (choose one):
□ "Bedtime was war. Then I found Modak."
□ "I don't remember the Ramayana. So we learn it together."
□ "My kid explained dharma to me. I'm still shocked."

DO NOT:
× Read from a script word-for-word
× Make claims we can't prove (e.g., "Modak will make your child a genius")
× Post without showing your child's real reaction (that is the proof)

APPROVAL: Send us the draft 24 hours before posting. We will approve 
within 6 hours.

Questions? WhatsApp me: [Your Number]
```

### Content Calendar Template (Print This)

| Day | Morning Story | Afternoon Post | Evening Reel | Night Story |
|-----|--------------|----------------|--------------|-------------|
| Mon | Motivation quote | — | "Wait For It" Transformation | Bedtime recommendation |
| Tue | Poll sticker | — | — | "Parent Confession" |
| Wed | — | Carousel: 7 Lessons | — | Behind-the-scenes |
| Thu | Question box | — | "Kid Explains Better" quiz | Community reshare |
| Fri | — | — | "Comparison" split-screen | "Quote Card" |
| Sat | Quiz sticker | — | — | Story of the Week launch |
| Sun | — | Brand Origin Story | — | User testimonial |

### Response Templates for Comments/DMs

**When someone says "This is exactly what I need":**
```
This makes our whole day 🪔 The first 3 stories are free — 
link in our bio. Let us know which story your little one 
loves first!
```

**When someone asks "How much does it cost?":**
```
Great question! You get 3 full stories completely free, 
no credit card needed. If your child loves it (and we think 
they will!), premium is ₹[price]/month. Less than one 
coffee for a month of bedtime peace ☕
```

**When someone says "I wish this existed when my kids were young":**
```
We hear this so often! If you have grandchildren, nieces, 
nephews, or friends with little ones — we'd be honored if 
you shared this with them. The stories belong to every 
child 💛
```

**When someone complains or leaves a negative comment:**
```
We're really sorry you had that experience. Can you DM us 
the details? Our founder reads every message and we want 
to make this right.
```

### Weekly Review Template (Fill This Every Sunday)

```
WEEK: ___

ORGANIC (Our Own Posts):
- Posts this week: ___
- Followers gained: ___
- Best performing post: ___
- Why it worked: ___

INFLUENCERS:
- Creators who posted: ___
- Total spend: ₹___
- Total installs from influencers: ___
- Best performer: ___ (CPI: ₹___)
- Worst performer: ___ (CPI: ₹___)

PAID ADS:
- Total spend: ₹___
- Total installs: ___
- CPI: ₹___
- Best ad creative: ___
- CTR of best ad: ___%

LEARNINGS:
1. ___
2. ___

NEXT WEEK PRIORITIES:
1. ___
2. ___
3. ___
```

---

## PART 5: Common Beginner Mistakes (Don't Do These)

| Mistake | Why It Kills You | What To Do Instead |
|---------|-----------------|-------------------|
| Posting once a week | Instagram buries inactive accounts | Post at least 5x/week to start |
| Rewriting the professional captions | You are not a copywriter. The captions in your playbook are tested and optimized. | Copy-paste verbatim. |
| Spending ₹50,000 on one big influencer | One post dies in 24 hours. You learn nothing. | Spend ₹5,000 on 10 micro-influencers. Test. Learn. Then scale. |
| Not tracking UTM links | You will not know which influencer or ad worked. You will waste everything. | Create a unique UTM for EVERY influencer and EVERY ad. |
| Freaking out when a post gets 50 views | New accounts start tiny. 50 views is normal. Consistency compounds. | Keep posting. The algorithm rewards consistency over 90 days. |
| Trying to sell in every post | People buy from people they trust. Not from billboards. | 80% value, 20% soft sell. Follow your playbook — it does this already. |
| Ignoring comments and DMs | Every reply is a relationship. Instagram sees engagement and shows your posts to more people. | Reply to EVERY comment and DM within 2 hours. |
| Launching paid ads before organic content | If someone clicks your ad and sees an empty Instagram page, they will not trust you. | Post for 2 weeks first. Build the page. Then run ads. |
| Making the app store page boring | Your ad traffic dies here if the page is ugly. | Follow the ASO checklist in Pre-Week 1. |
| Changing everything at once | If you change the ad AND the audience AND the budget, you won't know what worked. | Change ONE thing at a time. Test. Measure. Repeat. |

---

## PART 6: Your First 7 Days — Hour by Hour

### Day 1 (Monday) — Foundation
| Time | Task | How Long |
|------|------|---------|
| 9 AM | Create Instagram Business account | 30 min |
| 10 AM | Update app store description + screenshots | 2 hours |
| 1 PM | Set up Firebase tracking (or ask developer) | 1 hour |
| 3 PM | Read `Instagram Content Playbook` fully | 1 hour |
| 4 PM | Generate first 3 character images using prompts | 1 hour |

### Day 2 (Tuesday) — Content Creation
| Time | Task | How Long |
|------|------|---------|
| 9 AM | Generate 2 video clips using Veo3 prompts | 2 hours |
| 11 AM | Download CapCut (free editing app). Learn basics. | 1 hour |
| 2 PM | Edit first Reel: "Bedtime Was War" | 2 hours |
| 4 PM | Write out the caption + hashtags from playbook | 30 min |

### Day 3 (Wednesday) — Post #1
| Time | Task | How Long |
|------|------|---------|
| 7 PM | Post your first Reel at 8 PM | 15 min |
| 8 PM | Immediately post 3 Stories: Poll + Screenshot + Link | 15 min |
| 8:30 PM | Spend 30 min commenting on 10 parenting posts | 30 min |

### Day 4 (Thursday) — Community
| Time | Task | How Long |
|------|------|---------|
| 9 AM | Reply to all comments and DMs from yesterday | 30 min |
| 10 AM | Create Carousel: "One Story, Seven Lessons" | 2 hours |
| 2 PM | Post carousel | 15 min |
| 3 PM | Comment on 10 more parenting posts | 30 min |

### Day 5 (Friday) — Influencer Research
| Time | Task | How Long |
|------|------|---------|
| 9 AM | Open `marketing.yaml`. Find 20 nano/micro influencers. | 1 hour |
| 11 AM | Vet each one (check last post, comments, bio) | 1 hour |
| 2 PM | Send 10 DMs using the template | 1 hour |

### Day 6 (Saturday) — Batch Content
| Time | Task | How Long |
|------|------|---------|
| 9 AM | Film or generate 3 more Reels | 3 hours |
| 1 PM | Write captions for next week using playbook | 1 hour |
| 3 PM | Schedule posts (or set phone reminders to post) | 30 min |

### Day 7 (Sunday) — Review
| Time | Task | How Long |
|------|------|---------|
| 10 AM | Check Instagram Insights for all posts | 30 min |
| 11 AM | Fill out Weekly Review Template | 30 min |
| 12 PM | Send 10 more influencer DMs | 1 hour |
| 2 PM | Plan next week's content | 1 hour |

**Total time commitment: ~5 hours/day for 7 days, then ~2 hours/day ongoing.**

---

## PART 7: When to Spend Money (And How Much)

### The "Do Not Spend" Phase (Days 1-14)

**Spend: ₹0**
- Post your own content
- Reach out to nano influencers for free
- Comment, DM, engage manually
- Build your community organically

**Why:** You need to learn what content works before you pay to promote it.

### The "Small Test" Phase (Days 15-30)

**Spend: ₹15,000-25,000**
- ₹5,000-10,000: 2-3 micro-influencers (₹5,000 each)
- ₹5,000-10,000: Instagram ads at ₹500/day for 2 weeks
- ₹5,000: Content production (AI video tools, editing)

**Why:** Small enough that losing it doesn't hurt. Large enough to get real data.

### The "Double Down" Phase (Month 2-3)

**Spend: ₹30,000-50,000/month**
- Double the influencer tier that worked
- Increase ad budget on winning creatives
- Add retargeting ads

**Why:** You now KNOW what works. You are investing, not gambling.

### The "Scale" Phase (Month 4+)

**Spend: ₹50,000-2,00,000+/month**
- Launch macro-influencer campaigns
- Run always-on paid ads
- Build brand ambassador program

**Why:** You have a machine. Fuel it.

---

## PART 8: Success Metrics — What "Good" Looks Like

### Month 1 Targets (Realistic for Beginners)

| Metric | Target | If You Hit It |
|--------|--------|--------------|
| Instagram followers | 500-1,000 | You have a real audience |
| Organic Reel views (avg) | 500-2,000 | Your content is resonating |
| Influencer posts live | 3-5 | You have social proof |
| Installs from organic+influencers | 100-300 | Your funnel works |
| Paid ad CPI | Under ₹200 | Your ads are efficient |
| Total subscribers (paid) | 10-30 | You have product-market fit |

### Month 3 Targets

| Metric | Target |
|--------|--------|
| Instagram followers | 3,000-5,000 |
| Influencer posts live | 15-25 |
| Total installs | 1,000-2,000 |
| Paid ad CPI | Under ₹150 |
| Monthly subscribers (paid) | 100-200 |
| Monthly recurring revenue | ₹20,000-50,000 |

### Month 6 Targets

| Metric | Target |
|--------|--------|
| Instagram followers | 10,000+ |
| Influencer network | 50+ creators posted |
| Total installs | 5,000+ |
| Subscriber base | 500-1,000 |
| Monthly recurring revenue | ₹1,00,000+ |

---

## PART 9: Emergency Troubleshooting

### "My posts get no views"

**Causes & Fixes:**
1. **You post at wrong times** → Post at 8 PM when parents are free
2. **You don't use hashtags** → Copy-paste hashtags from playbook exactly
3. **You don't engage first** → Spend 30 min/day commenting before you post
4. **Your content is too promotional** → Follow the 80/20 rule from playbook
5. **You're too new** → It takes 2-4 weeks for Instagram to trust new accounts. Keep posting.

### "Influencers don't reply to my DMs"

**Causes & Fixes:**
1. **Your DM is too long** → Keep it under 100 words
2. **You didn't personalize** → Mention ONE specific thing from their content
3. **You asked for too much** → Start with free product, not paid collaboration
4. **You DMed at wrong time** → Send Tuesday-Thursday, 10 AM-12 PM
5. **Their DMs are closed** → Use email from their bio instead

### "My ads are too expensive (CPI > ₹300)"

**Causes & Fixes:**
1. **Your hook is boring** → Change ONLY the first 3 seconds
2. **Your audience is wrong** → Narrow it: Parents of 3-6 year olds only
3. **Your landing page is weak** → Redo app store screenshots
4. **Your offer is unclear** → "3 free stories" must be VISIBLE in first second
5. **Too much competition** → Try targeting tier-2 cities first (lower competition)

### "I got installs but no one subscribed"

**Causes & Fixes:**
1. **Onboarding is confusing** → Show the best story IMMEDIATELY, not a menu
2. **Trial is hard to find** → Make the "Start Free Trial" button impossible to miss
3. **No email/SMS reminder** → Send a reminder at day 5 of 7-day trial
4. **Stories aren't good enough** → Check: Do people complete the first story? If not, fix the story.
5. **Price is too high** → Test a lower price for 2 weeks

---

## PART 10: Your Weekly Rituals (Print and Tape to Wall)

### Every Morning (15 minutes)
```
[ ] Check Instagram notifications — reply to all comments/DMs
[ ] Check Firebase/AppsFlyer — how many installs yesterday?
[ ] Check one competitor's Instagram — what did they post?
```

### Every Afternoon (30 minutes)
```
[ ] Post today's content (Reel, Story, or Carousel)
[ ] Spend 15 min commenting on 10 posts in #parenting hashtags
[ ] Send 2-3 influencer DMs
```

### Every Sunday (1 hour)
```
[ ] Fill Weekly Review Template
[ ] Plan next week's content calendar
[ ] Generate/ film batch content for the week
[ ] Check ad performance (if running) — kill underperformers
[ ] Book or re-book influencers for next week
```

### Every Month (2 hours)
```
[ ] Review all numbers — what grew? What shrank?
[ ] Re-read the mistakes section — are you doing any of these?
[ ] Update content playbook with new ideas
[ ] Reach out to 5 NEW influencers
[ ] Test one new ad creative
```

---

## Final Words

You have every single asset you need. The scripts are written. The influencers are listed. The videos can be generated with copy-paste prompts. The captions are flawless.

**What separates the teams that win from the teams that don't:**
- **Winners post when they don't feel like it.**
- **Winners send the 20th DM after 19 rejections.**
- **Winners check their numbers every Sunday and kill their darlings.**
- **Winners don't wait for perfect — they launch, learn, and iterate.**

You don't need to understand marketing theory. You need to do the work today.

**Start now.**

---

*This guide was built specifically for the Modak team using your existing marketing materials. If any section is unclear, ask for a deeper walkthrough on that specific step.*
