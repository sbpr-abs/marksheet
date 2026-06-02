# STAGE 2 ELABORATED — Tracking & Analytics Setup
## For Non-Technical Teams: The Complete Walkthrough

---

## What Is "Tracking" and Why Do You Care?

**In plain English:** Tracking means putting invisible "checkpoints" inside your app so you know exactly what users do after they download it.

**Real example:**
- 100 people install Modak today
- Without tracking: "Hmm, I think some people used it?"
- With tracking: "67 people opened the app, 34 played a story, 12 completed one, 3 started a trial, and 1 paid ₹199. The 'Bedtime War' ad brought 40 of those installs at ₹15 each."

**Without tracking, every marketing decision is a guess. With tracking, it's math.**

---

## Part A: The Mindset (Read This Even If You Skip Everything Else)

### The 4 Numbers That Determine Your Success

If you only track 4 things for the next 6 months, track these:

| # | Name | What It Means | Your Target |
|---|------|--------------|-------------|
| **1** | **Installs** | Someone downloaded Modak | Daily count |
| **2** | **Trial Rate** | % of installers who started free trial | >15% |
| **3** | **Trial-to-Paid Rate** | % of trial users who paid you | >8% |
| **4** | **Night Streak 3** | % of users who used Modak 3 nights in a row | >25% |

**If Trial Rate is below 15%:** Your app onboarding is confusing. Fix the app, not the ads.

**If Trial-to-Paid is below 8%:** Your stories aren't sticky. Parents don't see enough value.

**If Night Streak 3 is below 25%:** Kids aren't loving the stories enough to come back.

These 3 numbers tell you exactly WHERE your problem is. Not IF you have a problem, but WHERE.

---

## Part B: Firebase Setup — Step by Step (No Coding Knowledge Required)

### What Is Firebase?

Firebase is a free Google tool that counts everything happening in your app. Google made it. It is trusted by millions of apps. It is free until you have hundreds of thousands of users.

**Think of it like a security camera for your app.** It watches (anonymously) what people do and writes it down in a dashboard you can read.

---

### Step 1: Create Your Firebase Account (15 Minutes)

#### 1.1 Go to Firebase
1. Open your web browser
2. Go to: `https://firebase.google.com`
3. Click the big blue button: **"Go to console"** (top-right)

#### 1.2 Sign In With Google
1. You will see a Google sign-in screen
2. Use the same Google account you use for Gmail/YouTube
3. If it asks for terms, click **"Accept"**

#### 1.3 Create a New Project
1. Click **"Create a project"**
2. Project name type: `modak-analytics`
   *(No spaces. No capital letters. Use exactly this format.)*
3. Click **"Continue"**
4. You will see "Enable Google Analytics for this project"
5. **MAKE SURE THIS IS TURNED ON (Blue toggle)**
6. Click **"Continue"**
7. It asks for Google Analytics account → Select "Default Account for Firebase" or create a new one called "Modak Analytics"
8. Click **"Create project"**
9. Wait 30-60 seconds while Firebase sets everything up
10. Click **"Continue"**

#### 1.4 What You Just Did
You created the "warehouse" where all your tracking data will live. Right now, the warehouse is empty. Next, you will connect your app to this warehouse.

---

### Step 2: Add Your App to Firebase (You Need Your Developer for This)

**Important:** Steps 2.1-2.4 below are things YOU do. Steps 2.5-2.8 are things YOUR DEVELOPER does. You cannot do the developer part without coding knowledge, but you MUST understand what they're doing so you can check their work.

#### Step 2.1: Get Your App's Package Name

**For Android:**
- Ask your developer: "What is our applicationId in build.gradle?"
- It looks like this: `com.yourcompany.modak`
- Write it down. You need it.

**For iOS:**
- Ask your developer: "What is our Bundle Identifier?"
- It looks like this: `com.yourcompany.modak`
- Write it down.

**If you are the developer**, you already know this. It's in your project settings.

#### Step 2.2: Register Your App in Firebase
1. In the Firebase console (`console.firebase.google.com`), click your `modak-analytics` project
2. You see a page with icons: **iOS**, **Android**, and **Web**
3. Click the **Android icon** (green robot)
4. Enter your **Android package name** (Step 2.1)
5. Enter app nickname: `Modak Android`
6. Skip "Debug signing certificate" for now
7. Click **"Register app"**
8. Firebase gives you a file called `google-services.json`
9. **DOWNLOAD THIS FILE.** It is gold. Do not lose it.
10. Click **"Next"**
11. Now click the **iOS icon** (Apple logo)
12. Enter your **iOS bundle ID** (Step 2.1)
13. Enter app nickname: `Modak iOS`
14. Click **"Register app"**
15. Firebase gives you a file called `GoogleService-Info.plist`
16. **DOWNLOAD THIS FILE.**
17. Click **"Next"**

#### Step 2.3: Send the Files to Your Developer

Send your developer this exact message:

```
Hi [Developer Name],

I created a Firebase project for Modak analytics. I need you to add the 
config files to our app.

FOR ANDROID:
1. Download this file (attached): google-services.json
2. Put it inside the `app/` folder (same level as the `src/` folder)
3. Add this to your `build.gradle` (project level):
   classpath 'com.google.gms:google-services:4.4.1'
4. Add this to your `build.gradle` (app level):
   apply plugin: 'com.google.gms.google-services'
   implementation platform('com.google.firebase:firebase-bom:32.7.0')
   implementation 'com.google.firebase:firebase-analytics'

FOR iOS:
1. Download this file (attached): GoogleService-Info.plist
2. Add it to the Xcode project root
3. Install Firebase pods:
   pod 'Firebase/Analytics'

Both files are attached. This should not take more than 30 minutes.

Please confirm when done so I can verify it's working.
```

**Attach both files to the message.**

#### Step 2.4: What the Developer Does Next (30 Minutes)

After adding those files, the developer must add code that "fires" (sends) events to Firebase. This is the tracking code.

You do not need to write this code. But you must tell the developer EXACTLY which events to add. We will cover this in **Part C** below.

#### Step 2.5: How to Check If the Developer Did It Right

After your developer says "done," do this test:

1. In Firebase console, click **"Analytics"** (left menu)
2. Click **"Dashboard"**
3. Click the **"DebugView"** tab (or card)
4. You will see a screen with "No devices currently recording"
5. Open Modak on your phone
6. On your computer, the DebugView should show colored bubbles appearing
7. Look for `user_engagement` and `session_start` — these happen automatically

If you see bubbles appearing in real-time when you use the app, **Firebase is connected properly.**

If nothing appears after 2 minutes, Firebase is NOT connected. Ask your developer to check again.

---

## Part C: The 6 Events You Must Add (Send This Exact List to Your Developer)

### What Is an "Event"?

An event is just a signal sent to Firebase when something happens:
- User opens app → `app_opened` event fires
- User taps a story → `story_started` event fires
- User finishes paying → `subscription_purchased` event fires

**Why 6 events?** Because any more is confusing for beginners. Any fewer and you're flying blind.

---

### The Complete Event Specification

Copy-paste the ENTIRE section below into a document and send it to your developer. This is their instruction manual.

---

#### 📋 DEVELOPER INSTRUCTIONS — MODAK ANALYTICS EVENTS

**Project:** Modak Analytics Tracking
**Platform:** Android + iOS
**Tool:** Firebase Analytics
**Deadline:** [Insert Date — 2 days from now]

---

**Step 1: Initialize Firebase**

This should already be done after you added the config files (google-services.json and GoogleService-Info.plist). Verify by checking if `FirebaseApp.initializeApp(context)` runs on app launch.

---

**Step 2: Create the Analytics Helper Class**

Create a file called `ModakAnalytics.kt` (Android) or `ModakAnalytics.swift` (iOS).

This class should wrap Firebase Analytics so every event goes through one place.

**Android (Kotlin):**
```kotlin
package com.yourcompany.modak

import android.content.Context
import android.os.Bundle
import com.google.firebase.analytics.FirebaseAnalytics

class ModakAnalytics(context: Context) {
    private val firebaseAnalytics: FirebaseAnalytics = FirebaseAnalytics.getInstance(context)

    fun logAppOpened() {
        firebaseAnalytics.logEvent(FirebaseAnalytics.Event.APP_OPEN, null)
    }

    fun logStoryStarted(storyName: String) {
        val bundle = Bundle().apply {
            putString("story_name", storyName)
        }
        firebaseAnalytics.logEvent("story_started", bundle)
    }

    fun logStoryCompleted(storyName: String) {
        val bundle = Bundle().apply {
            putString("story_name", storyName)
        }
        firebaseAnalytics.logEvent("story_completed", bundle)
    }

    fun logTrialStarted() {
        firebaseAnalytics.logEvent("trial_started", null)
    }

    fun logSubscriptionPurchased(amount: Double, currency: String = "INR") {
        val bundle = Bundle().apply {
            putDouble(FirebaseAnalytics.Param.VALUE, amount)
            putString(FirebaseAnalytics.Param.CURRENCY, currency)
        }
        firebaseAnalytics.logEvent("subscription_purchased", bundle)
    }

    fun logNightStreak3() {
        firebaseAnalytics.logEvent("night_streak_3", null)
    }
}
```

**iOS (Swift):**
```swift
import Foundation
import FirebaseAnalytics

class ModakAnalytics {
    static let shared = ModakAnalytics()
    
    func logAppOpened() {
        Analytics.logEvent(AnalyticsEventAppOpen, parameters: nil)
    }
    
    func logStoryStarted(storyName: String) {
        Analytics.logEvent("story_started", parameters: [
            "story_name": storyName
        ])
    }
    
    func logStoryCompleted(storyName: String) {
        Analytics.logEvent("story_completed", parameters: [
            "story_name": storyName
        ])
    }
    
    func logTrialStarted() {
        Analytics.logEvent("trial_started", parameters: nil)
    }
    
    func logSubscriptionPurchased(amount: Double, currency: String = "INR") {
        Analytics.logEvent("subscription_purchased", parameters: [
            AnalyticsParameterValue: amount,
            AnalyticsParameterCurrency: currency
        ])
    }
    
    func logNightStreak3() {
        Analytics.logEvent("night_streak_3", parameters: nil)
    }
}
```

---

**Step 3: Call These Events from Your App Code**

Here is EXACTLY when to call each event:

| Event | When to Fire | What It Tells Us |
|-------|-------------|-----------------|
| `logAppOpened()` | Every time the app launches or comes to foreground | "Did users actually open the app today?" |
| `logStoryStarted()` | When user taps the "Play" button on any story | "Are our stories attractive enough to tap?" |
| `logStoryCompleted()` | When the story audio reaches 95% completion | "Did they FINISH the story or abandon it?" |
| `logTrialStarted()` | When user taps "Start Free Trial" and it succeeds | "How many installers convert to trial?" |
| `logSubscriptionPurchased()` | When payment gateway confirms success | "Are we making money?" |
| `logNightStreak3()` | When user completes a story on their 3rd distinct night | "Are users forming a HABIT?" |

**For `Night Streak 3`, use this logic:**
```
- Store the date locally every time a story is completed
- Check if the user has completed at least one story on 3 DIFFERENT calendar dates
- When the 3rd distinct date is reached, fire logNightStreak3() — but ONLY ONCE per user
- Reset if user hasn't used app for 14 days (optional)
```

**For `StoryCompleted`, do NOT fire if:**
- User skips to the end
- User closes app within first 10% of story
- Only fire when 95% of audio has played

**For `SubscriptionPurchased`, include:**
- The exact amount (e.g., 199.0 for ₹199/month or 999.0 for ₹999/year)
- Currency "INR" always

---

**Step 4: Test Everything**

After implementing all events, do this test sequence:

1. Fresh install Modak on a test device
2. Open app → Check Firebase DebugView for `app_opened`
3. Tap a story → Check for `story_started` with story_name parameter
4. Listen to 95% of story → Check for `story_completed`
5. Start free trial → Check for `trial_started`
6. Use app on Day 2 → Check for `story_started` again
7. Use app on Day 3 → Check for `night_streak_3` (one-time only)

Send screenshots of DebugView to the marketing team confirming each event appears.
```

---

### What If You Don't Have a Developer? (Solo Founder Scenario)

**If you built Modak yourself and need to add this yourself:**

**Android (Flutter/Dart):**
```dart
import 'package:firebase_analytics/firebase_analytics.dart';

class ModakAnalytics {
  static final FirebaseAnalytics analytics = FirebaseAnalytics.instance;

  static Future<void> logAppOpened() async {
    await analytics.logAppOpen();
  }

  static Future<void> logStoryStarted(String storyName) async {
    await analytics.logEvent(
      name: 'story_started',
      parameters: {'story_name': storyName},
    );
  }

  static Future<void> logStoryCompleted(String storyName) async {
    await analytics.logEvent(
      name: 'story_completed',
      parameters: {'story_name': storyName},
    );
  }

  static Future<void> logTrialStarted() async {
    await analytics.logEvent(name: 'trial_started');
  }

  static Future<void> logSubscriptionPurchased(double amount) async {
    await analytics.logEvent(
      name: 'subscription_purchased',
      parameters: {
        'value': amount,
        'currency': 'INR',
      },
    );
  }

  static Future<void> logNightStreak3() async {
    await analytics.logEvent(name: 'night_streak_3');
  }
}
```

**React Native:**
```javascript
import analytics from '@react-native-firebase/analytics';

const ModakAnalytics = {
  logAppOpened: () => analytics().logAppOpen(),
  
  logStoryStarted: (storyName) => 
    analytics().logEvent('story_started', { story_name: storyName }),
  
  logStoryCompleted: (storyName) => 
    analytics().logEvent('story_completed', { story_name: storyName }),
  
  logTrialStarted: () => 
    analytics().logEvent('trial_started'),
  
  logSubscriptionPurchased: (amount) => 
    analytics().logEvent('subscription_purchased', { value: amount, currency: 'INR' }),
  
  logNightStreak3: () => 
    analytics().logEvent('night_streak_3'),
};

export default ModakAnalytics;
```

**Unity/C#:**
```csharp
using Firebase.Analytics;

public static class ModakAnalytics
{
    public static void LogAppOpened()
    {
        FirebaseAnalytics.LogEvent(FirebaseAnalytics.EventAppOpen);
    }

    public static void LogStoryStarted(string storyName)
    {
        FirebaseAnalytics.LogEvent("story_started", "story_name", storyName);
    }

    public static void LogStoryCompleted(string storyName)
    {
        FirebaseAnalytics.LogEvent("story_completed", "story_name", storyName);
    }

    public static void LogTrialStarted()
    {
        FirebaseAnalytics.LogEvent("trial_started");
    }

    public static void LogSubscriptionPurchased(double amount)
    {
        FirebaseAnalytics.LogEvent("subscription_purchased",
            new Parameter("value", amount),
            new Parameter("currency", "INR"));
    }

    public static void LogNightStreak3()
    {
        FirebaseAnalytics.LogEvent("night_streak_3");
    }
}
```

---

## Part D: How to Read Your Data (The Dashboard You Will Check Every Sunday)

### The Firebase Dashboard Walkthrough

Once events are firing, go to: `console.firebase.google.com` → Your project → **Analytics** → **Dashboard**

#### Card 1: Users
- **Active users:** How many people opened Modak today? 
- **Compare to yesterday:** Is this number growing?

#### Card 2: Revenue
- Appears automatically from `subscription_purchased` events
- Shows total money made today

#### Card 3: Engagement
- **Average engagement time:** How long do people stay in the app?
- If this is under 2 minutes, your stories might be boring or confusing

### The Events Tab (Where the Gold Lives)

Click **Analytics** → **Events**

You will see a table like this:

```
Event Name            | Count | Users
----------------------|-------|------
app_opened            | 1,240 | 890
story_started         |  534  | 412
story_completed       |  198  | 167
trial_started         |   89  |  78
subscription_purchased|   12  |  12
night_streak_3        |   34  |  34
```

**How to read this:**

1. **890 people opened the app, but only 412 started a story.** 
   → 54% of people opened but didn't even try a story. Your home screen is probably confusing.

2. **412 people started a story, but only 167 finished it.**
   → 60% abandonment. Are stories too long? Too boring? Technical issue causing crashes?

3. **Only 78 people started a trial out of 890 openers.**
   → Trial rate = 78/890 = 8.8%. You want 15%+. Your trial prompt is too hidden or too scary.

4. **12 people paid out of 78 who tried.**
   → Trial-to-paid = 15.4%. That's actually excellent (target is 8%+).

**This dashboard tells you what to fix without guessing.**

---

## Part E: UTM Links — The Simplest Explanation on Earth

### What Is a UTM Link?

A UTM link is just your normal app store link with invisible labels attached. It tells you WHERE each install came from.

**Normal link:**
```
https://play.google.com/store/apps/details?id=com.modak.app
```
*If 100 people install, you know nothing about where they came from.*

**UTM link:**
```
https://play.google.com/store/apps/details?id=com.modak.app
  &referrer=utm_source%3DInstagram%26utm_medium%3Dreel%26utm_campaign%3Dweek1%26utm_content%3Dbizzy_as_a_baby
```
*If 100 people install, Firebase tells you exactly how many came from that specific Instagram Reel by that specific influencer.*

### How to Create UTM Links (Without Remembering Anything)

**Method: The Google Campaign URL Builder**

1. Go to: `https://ga-dev-tools.google/ga4/campaign-url-builder/`
2. Fill in these fields:

| Field | What to Put | Example |
|-------|------------|---------|
| **Website URL** | Your Play Store link | `https://play.google.com/store/apps/details?id=com.modak.app` |
| **Campaign Source** | Where is this link? | `Instagram` or `YouTube` or `Email` |
| **Campaign Medium** | What type of content? | `reel` or `story` or `ad` or `email` |
| **Campaign Name** | Your internal name | `week1` or `influencer_launch` or `bedtime_war_ad` |
| **Campaign Content** | The specific creator/ad | `bizzy_as_a_baby` or `ad_bedtime_war` |

3. Click **"Generate URL"**
4. Copy the long link it gives you
5. Use THAT link, not your normal store link

### UTM Naming Convention for Modak

To stay organized, use this exact pattern always:

```
utm_source = Platform name (lowercase)
    Options: instagram, youtube, facebook, email, whatsapp, twitter

utm_medium = Content format (lowercase)
    Options: reel, story, post, ad, dm, bio, email, blog

utm_campaign = Your campaign phase
    Options: organic, influencer_launch, paid_test_1, retargeting

utm_content = The specific person or asset
    Options: bizzy_as_a_baby, nilan_and_mommy, ad_bedtime_war, ad_ravan_quiz
```

### Your Link Bank (Pre-Built)

Here are your first 10 links, ready to copy-paste. Just replace `YOUR_PACKAGE_NAME` with your real one.

| # | Purpose | UTM Link |
|---|---------|----------|
| 1 | Your default IG bio link | `https://play.google.com/store/apps/details?id=YOUR_PACKAGE_NAME&referrer=utm_source%3Dinstagram%26utm_medium%3Dbio%26utm_campaign%3Dorganic` |
| 2 | Influencer @bizzy.as.a.baby | `https://play.google.com/store/apps/details?id=YOUR_PACKAGE_NAME&referrer=utm_source%3Dinstagram%26utm_medium%3Dreel%26utm_campaign%3Dinfluencer_launch%26utm_content%3Dbizzy_as_a_baby` |
| 3 | Influencer @nilan_and_mommy | `https://play.google.com/store/apps/details?id=YOUR_PACKAGE_NAME&referrer=utm_source%3Dinstagram%26utm_medium%3Dreel%26utm_campaign%3Dinfluencer_launch%26utm_content%3Dnilan_and_mommy` |
| 4 | Paid Ad — Bedtime War | `https://play.google.com/store/apps/details?id=YOUR_PACKAGE_NAME&referrer=utm_source%3Dmeta%26utm_medium%3Dad%26utm_campaign%3Dpain001%26utm_content%3Dad_bedtime_war` |
| 5 | Paid Ad — Ramayana | `https://play.google.com/store/apps/details?id=YOUR_PACKAGE_NAME&referrer=utm_source%3Dmeta%26utm_medium%3Dad%26utm_campaign%3Dpain001%26utm_content%3Dad_ramayana` |
| 6 | Your Story swipe-up | `https://play.google.com/store/apps/details?id=YOUR_PACKAGE_NAME&referrer=utm_source%3Dinstagram%26utm_medium%3Dstory%26utm_campaign%3Dorganic` |
| 7 | Email to users | `https://play.google.com/store/apps/details?id=YOUR_PACKAGE_NAME&referrer=utm_source%3Demail%26utm_medium%3Demail%26utm_campaign%3Dnewsletter` |
| 8 | WhatsApp share | `https://play.google.com/store/apps/details?id=YOUR_PACKAGE_NAME&referrer=utm_source%3Dwhatsapp%26utm_medium%3Dmessage%26utm_campaign%3Dorganic` |
| 9 | Reddit /r/Parenting | `https://play.google.com/store/apps/details?id=YOUR_PACKAGE_NAME&referrer=utm_source%3Dreddit%26utm_medium%3Dpost%26utm_campaign%3Dorganic%26utm_content%3Dr_parenting` |
| 10 | Google Search Ad | `https://play.google.com/store/apps/details?id=YOUR_PACKAGE_NAME&referrer=utm_source%3Dgoogle%26utm_medium%3Dcpc%26utm_campaign%3Dsearch_ads%26utm_content%3Dbedtime_stories_keyword` |

**Make a Google Sheet right now. Column headers:**
- Link Name | UTM Link | Where Used | Installs From This Link

**Update the "Installs" column every Sunday using Firebase data.**

---

## Part F: The Sunday Dashboard Review (30 Minutes Per Week)

### Your Weekly Spreadsheet Template

Create a Google Sheet called **"Modak Marketing Dashboard March 2026"**

**Sheet 1: Weekly Metrics**

| Metric | Week 1 | Week 2 | Week 3 | Week 4 | Month Target |
|--------|--------|--------|--------|--------|-------------|
| Total installs | | | | | 500 |
| Organic installs (from UTM) | | | | | 150 |
| Influencer installs (from UTM) | | | | | 200 |
| Paid ad installs (from UTM) | | | | | 150 |
| Trial starters | | | | | 75 |
| Trial rate (%) | | | | | 15% |
| Subscribers | | | | | 15 |
| Trial-to-paid (%) | | | | | 8% |
| Revenue (₹) | | | | | ₹2,985 |
| Night streak 3 users | | | | | 50 |
| Instagram followers | | | | | 1,000 |

**Sheet 2: Install Sources**

| Source | Link | Installs | Cost | CPI (₹) | Notes |
|--------|------|----------|------|---------|-------|
| @bizzy.as.a.baby | [LINK] | | ₹0 | | |
| @nilan_and_mommy | [LINK] | | ₹5,000 | | |
| Ad - Bedtime War | [LINK] | | ₹3,500 | | |
| Ad - Ramayana | [LINK] | | ₹3,500 | | |
| Instagram Bio | [LINK] | | ₹0 | | |
| WhatsApp share | [LINK] | | ₹0 | | |

### How to Get Install Numbers from Firebase

1. Go to `console.firebase.google.com`
2. Click **Analytics** → **Attribution** → **Conversions**
3. OR go to **Analytics** → **Events** → Click `app_opened` → **Add filter** by UTM
4. If Firebase doesn't show UTM easily, use the Google Play Console:
   - Go to `play.google.com/console`
   - Click **Statistics** → **Installs** → **Filter by UTM**

**Alternative (Simpler):** Give each influencer a unique referral CODE inside the app (not just UTM). When users enter `BIZZY10`, you know it came from @bizzy.as.a.baby.

---

## Part G: Troubleshooting Table

| Problem | How You Know | The Fix |
|---------|-------------|---------|
| Events not showing in DebugView | You open app, DebugView stays empty | Developer forgot `Firebase.initializeApp()`. Send them back. |
| Events show in DebugView but not in Dashboard | Debug works, but dashboard shows 0 | Firebase takes 24 hours to process. Wait. Or check "Today" filter. |
| Trial rate is 5% too low | 100 installs, only 5 trials | Your trial button is hidden. Move it to home screen. Or reduce trial friction. |
| Story completion is 20% too low | 100 starts, 20 completions | Stories are too long. Split them. Or your audio crashes. Test on old phone. |
| Night streak is 0% | Nobody uses app 3 nights in a row | Send push notification: "Ready for tonight's story?" at 7 PM. |
| UTM links aren't tracking | Everyone shows as "organic/direct" | Play Store referral API has bugs. Use in-app referral CODES as backup. |
| Revenue shows in app but not Firebase | Subscribers exist, Firebase says ₹0 | Developer forgot to include `value` parameter. Check code. |
| Same user shows up 50 times | One user creates 50 sessions | Make sure `logAppOpened()` only fires on actual cold starts, not every screen. |

---

## Part H: Summary Checklist

| # | Task | Who Does It | Time | Done? |
|---|------|------------|------|-------|
| 1 | Create Firebase project at firebase.google.com | You (marketing) | 15 min | ☐ |
| 2 | Get package name / bundle ID from developer | Developer | 5 min | ☐ |
| 3 | Register Android app in Firebase, download JSON | You | 10 min | ☐ |
| 4 | Register iOS app in Firebase, download plist | You | 10 min | ☐ |
| 5 | Send files + developer instructions to developer | You | 10 min | ☐ |
| 6 | Developer adds config files and tracking code | Developer | 2-3 hours | ☐ |
| 7 | Developer tests all 6 events in DebugView | Developer | 30 min | ☐ |
| 8 | Marketing verifies DebugView shows bubbles | You | 10 min | ☐ |
| 9 | Marketing waits 24 hours, checks Events dashboard | You | 5 min | ☐ |
| 10 | Create UTM link bank in Google Sheet | You | 20 min | ☐ |
| 11 | Set Sunday reminder to review Dashboard | You | 2 min | ☐ |

---

## Part I: What Stage 2 Unlocks

Once this is done, you are ready for **Stage 3: Create Instagram Business Account & Post First Content.** Why? Because now when parents start finding you, you will KNOW where they came from and whether they actually used the app.

You can go to Stage 3 even while your developer is still adding Firebase. Start building your Instagram presence now — the tracking will be ready when your first post goes live.

**Ready for Stage 3?**
