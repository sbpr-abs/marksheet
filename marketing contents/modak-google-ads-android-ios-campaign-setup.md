# Modak Google Ads Setup Guide (Android + iOS)

**Purpose:** Step-by-step setup for separate Google Ads campaigns for Android and iOS users.  
**Goal:** Get cleaner attribution, better budget control, and higher conversion efficiency.

---

## 1) Why Separate Android and iOS Campaigns

Create separate App Campaigns because:
- CPI and conversion behavior differ by OS
- Attribution quality differs (iOS ATT/SKAN constraints)
- Budget control and scaling decisions are easier
- Reporting is clearer (cost per trial / paid by OS)

**Do this:**
- `MODAK_GOOGLE_APP_ANDROID_INSTALLS`
- `MODAK_GOOGLE_APP_IOS_INSTALLS`

---

## 2) Pre-Launch Checklist (Must complete first)

## A) App & Store Readiness
- [ ] Google Play listing is finalized (screenshots, description, ratings, privacy info)
- [ ] Apple App Store listing is finalized (screenshots, subtitle, privacy labels)
- [ ] Both store pages clearly mention: **"3 stories free • No credit card"**

## B) Measurement Setup
- [ ] Firebase integrated in app
- [ ] Google Ads linked to Firebase/GA4
- [ ] Conversion events created and imported into Google Ads

### Events to track (both OS)
1. `first_open` / install
2. `app_opened`
3. `story_started`
4. `story_completed`
5. `trial_started`
6. `subscription_purchased`
7. `night_streak_3`

## C) iOS-specific Requirements
- [ ] ATT prompt implemented with clear user explanation
- [ ] SKAdNetwork setup validated
- [ ] Longer reporting window expectation documented (iOS delayed/aggregated)

---

## 3) Campaign Structure

## Campaign 1: Android App Campaign
- Name: `MODAK_GOOGLE_APP_ANDROID_INSTALLS`
- Platform: Android app (Play Store)
- Objective: App installs (or in-app actions once enough data)
- Initial budget share: **60–70%** of Google app budget

## Campaign 2: iOS App Campaign
- Name: `MODAK_GOOGLE_APP_IOS_INSTALLS`
- Platform: iOS app (App Store)
- Objective: App installs (or in-app actions later)
- Initial budget share: **30–40%** of Google app budget

> Do not combine Android and iOS in one App Campaign.

---

## 4) Creative Asset Pack (Provide to both campaigns)

Upload multiple asset formats so Google can optimize placements:

## Video assets
- Portrait: **1080x1920 (9:16)**
- Landscape: **1920x1080 (16:9)**
- Square: **1080x1080 (1:1)**

## Image assets
- **1200x628 (1.91:1)**
- **1200x1200 (1:1)**

## Text assets
- 5–10 headlines
- 5 descriptions

### Core messaging theme for Modak
- Pain: bedtime chaos
- Solution: 10-minute story calm
- Trust: no ads, kid-safe, values-based
- Offer: 3 free stories, no credit card

### OS-specific end card variants
- Android creative: Google Play badge
- iOS creative: App Store badge

---

## 5) Budget & Bidding Setup

## Recommended starter budget (example)
If Google budget = ₹60,000/month:
- Android: ₹36,000–₹42,000
- iOS: ₹18,000–₹24,000

## Bidding strategy by stage
### Stage 1 (first 2 weeks)
- Optimize for installs (gather data quickly)

### Stage 2 (after conversion volume)
- Move to in-app action optimization (`trial_started` or `subscription_purchased` if volume supports)

---

## 6) Launch Workflow (Step-by-Step)

1. Create Android App Campaign
2. Add Android asset pack + Play Store destination
3. Set Android budget and launch
4. Create iOS App Campaign
5. Add iOS asset pack + App Store destination
6. Set iOS budget and launch
7. Verify conversions flowing for each campaign
8. Wait minimum learning period before major edits:
   - Android: 3–5 days
   - iOS: 7–10 days

---

## 7) KPI Dashboard (Track by OS separately)

## Core KPIs
- Spend
- Installs
- CPI
- Install → Story Start rate
- Install → Trial rate
- Trial → Paid rate
- Cost per trial
- Cost per paid subscriber

## Decision rule
Never scale or kill based on CPI alone. Use **cost per trial** and **cost per paid**.

---

## 8) Optimization Rules

## Pause/Review creative when
- CPI is much higher than target after sufficient volume
- Install-to-story-start is low
- Trial starts are weak despite installs

## Scale when
- Cost per trial is stable and improving
- Paid conversion trend is healthy
- Retention quality (D7) is acceptable

## Budget scaling
- Increase in **small steps (10–20%)**
- Avoid sudden large jumps

---

## 9) Common Mistakes to Avoid

1. Mixing Android + iOS in one campaign
2. Using same destination links and not checking store routing
3. Judging iOS too early (attribution lag)
4. Optimizing only for installs instead of downstream quality
5. Making frequent major edits during learning phase

---

## 10) Suggested Naming Convention

- Campaigns:
  - `MODAK_GOOGLE_APP_ANDROID_INSTALLS`
  - `MODAK_GOOGLE_APP_IOS_INSTALLS`
- Assets:
  - `MODAK_BedtimeCalm_V1_9x16_Android`
  - `MODAK_BedtimeCalm_V1_9x16_iOS`
- Reports:
  - `MODAK_Daily_OS_Performance`

---

## 11) 14-Day Starter Plan

## Day 1–2
- Finalize asset pack, store pages, conversion mapping

## Day 3
- Launch both campaigns (separate)

## Day 5
- Android initial quality check

## Day 7–8
- iOS first meaningful review

## Day 10
- Pause weak assets, add 1–2 new variants

## Day 14
- Rebalance budget based on cost per trial and early paid signals

---

## 12) Final Principle

For Modak, keep one brand story but treat Android and iOS as separate performance systems.  
This is the most reliable way to improve ROI and scale safely.
