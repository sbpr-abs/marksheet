# Modak Marketing: Android vs iOS Differences (Execution Document)

**Prepared for:** Modak growth team  
**Purpose:** Define how marketing should differ for Android and iOS users across Google Ads, Instagram/Meta, and YouTube.

---

## 1) Executive Summary

Use the **same brand story** for both OS audiences (parent pain-point, bedtime calm, values-based stories), but run **separate campaign structures** for Android and iOS.

Why:
- Android and iOS users differ in install cost, conversion behavior, and attribution visibility.
- If combined, optimization becomes noisy and budget shifts incorrectly.

**Rule of thumb:**
- **Creative theme = shared**
- **Campaign setup, links, tracking, budget decisions = OS-specific**

---

## 2) Core Differences at a Glance

| Area | Android | iOS | What Modak should do |
|---|---|---|---|
| Install Cost (CPI) | Usually lower | Usually higher | Separate bids and budgets |
| Scale Volume | Higher | Lower | Use Android for scale, iOS for quality/LTV tests |
| Attribution Clarity | Better visibility | More constrained (ATT/SKAN) | Use OS-wise reporting and longer iOS learning windows |
| Optimization Speed | Faster | Slower | Don’t judge iOS too early (wait longer) |
| User Spend Potential | Varies by market | Often higher willingness to pay | Track trial-to-paid by OS, not just CPI |
| Creative Preference | Utility + value messaging works | Premium + trust messaging often works better | Keep same story, tune copy emphasis |

---

## 3) Channel-wise: Is it the same on YouTube and Instagram?

## What is the same
- Hooks and story concepts can be reused.
- Visual narrative can remain consistent.
- Most raw assets can be reused.

## What must differ
- App store destination (Play Store vs App Store).
- End cards/store badges by OS.
- Campaign separation and budget control by OS.
- Measurement interpretation (especially iOS attribution delays).

So for both **Instagram** and **YouTube**:  
**Same creative foundation, different routing + optimization.**

---

## 4) Campaign Architecture (Recommended)

## A) Meta (Instagram/Facebook)
Create separate install campaigns:
1. `MODAK_META_ANDROID_INSTALLS`
2. `MODAK_META_IOS_INSTALLS`
3. `MODAK_META_RETARGETING_ALL`

Inside each campaign:
- 2–3 ad sets (broad parents, interest stack, language test)
- 4–6 creatives each (same concept, OS-specific end cards/links)

## B) Google Ads
Create separate app campaigns:
1. `MODAK_GOOGLE_ANDROID_UAC`
2. `MODAK_GOOGLE_IOS_UAC`
3. `MODAK_YOUTUBE_AWARENESS` (split ad groups by OS link destination)

## C) Search (if enabled)
- Separate campaigns by OS when possible if post-install quality differs.
- Brand + intent clusters same, links and performance analysis separate.

---

## 5) Budget Strategy by OS (Starter)

For India-first launch (month 1):
- **Android:** 60–75% of paid budget
- **iOS:** 25–40% of paid budget

Reason:
- Android gives faster install volume and learning.
- iOS needs controlled testing and quality measurement (trial/paid rates).

Rebalance monthly using:
- CPI
- Trial Start Rate
- Paid Conversion Rate
- Day-7 retention
- 30-day payback

---

## 6) Creative & Messaging Differences

Use same core pain-point: **“Bedtime chaos → story calm.”**

## Android copy emphasis
- Value + utility + free entry
- Example angle: “3 free stories. No credit card.”

## iOS copy emphasis
- Trust + premium feel + quality bedtime experience
- Example angle: “Calm, ad-free, values-based bedtime stories.”

## Asset differences needed
- End card A: Google Play badge
- End card B: App Store badge
- Deep links and tracking links separated by OS

---

## 7) Tracking & Attribution Setup

## Android (baseline)
- Firebase events
- Meta SDK events
- Google Ads conversion integration
- UTM/referrer hygiene mandatory

## iOS (mandatory extras)
- ATT prompt strategy (ethical + clear value explanation)
- SKAdNetwork mapping configured
- Prefer MMP (AppsFlyer/Adjust) as spend scales
- Expect delayed/aggregated reporting

## Events to track for both OS
1. `install`
2. `app_opened`
3. `story_started`
4. `story_completed`
5. `trial_started`
6. `subscription_purchased`
7. `night_streak_3`

**Important:** Never optimize only on CPI. Optimize by **cost per trial** and **cost per paid subscriber** by OS.

---

## 8) App Store Destination Differences

## Android (Google Play)
- Visuals can be more direct and utility-led.
- Highlight: free stories, value, local language support.

## iOS (App Store)
- Premium design consistency matters more.
- Highlight: ad-free safety, calm bedtime, trust and quality.

Maintain separate screenshot sets and copy variants if conversion gap is large.

---

## 9) KPI Benchmarks (Working Targets, adjust with real data)

| KPI | Android | iOS |
|---|---:|---:|
| CPI | Lower target | Higher acceptable target |
| Install → Story Start | 40%+ | 40%+ |
| Install → Trial | 8–15% | 8–15% (often quality-led) |
| Trial → Paid | Measure by cohort | Measure by cohort |
| Evaluation window | 3–5 days | 7–10 days |

Use iOS decisions on longer windows due to attribution lag.

---

## 10) Common Mistakes to Avoid

1. Combining Android+iOS in one install campaign.
2. Using same link/UTM across both OS.
3. Killing iOS campaigns too early based on CPI alone.
4. Not separating store badges/end cards by OS.
5. Reporting only installs, not trial and paid conversion by OS.

---

## 11) 30-Day Action Plan

## Week 1
- Create separate campaign naming, links, and dashboard views by OS.
- Build OS-specific end cards and store routing.

## Week 2
- Launch Meta + Google app campaigns split by OS.
- Keep budgets conservative and learning-focused.

## Week 3
- Pause weak creatives by OS; scale winners gradually (+20% steps).
- Compare Android vs iOS on cost per trial.

## Week 4
- Rebalance budget based on trial-to-paid quality.
- Prepare next month’s OS-specific creative iterations.

---

## 12) Final Operating Principle

For Modak, treat Android and iOS as **two different performance systems** under one brand.  
Keep storytelling unified, but keep acquisition mechanics and measurement separate.

That gives you faster learning, cleaner attribution, and better ROI decisions.
