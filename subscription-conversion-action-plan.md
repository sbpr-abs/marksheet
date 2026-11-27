# Subscription Conversion Action Plan

**Prepared from:** The last three subscription-conversion discussions in this session and the analytics documents in `analytics-report/`  
**Purpose:** Get the first verified paid subscriptions, understand why users do not buy, and measure acquisition cost without making unsupported budget decisions.

## Executive summary

The immediate problem is not known to be checkout failure. The team reports that plan selection and checkout work, but no subscriptions have been received. The current reports show installs and subscription-page activity, but no verified paid-subscription count or revenue. Therefore:

- Treat the absence of subscriptions as a real business issue, while checking Play Console and payment/backend records to rule out an analytics-only gap.
- Do not rebuild the checkout or app UI without evidence of a defect. The subscription page is editable, and the team can improve its explanation of the offer, pricing clarity, campaign messaging, user research, and measurement.
- Do not scale campaigns on clicks or installs alone. First understand which users intentionally consider the plans and which step prevents payment.
- No change can guarantee a purchase. The goal is to communicate genuine value, reach users who want it, remove avoidable friction, and learn from their decisions without pressure or misleading claims.

## What the reports tell us

The latest consistent Google Ads campaign snapshot covers **Nov 1–26, 2026**. It records the following:

| Campaign | Ads-reported install signals | Spend | Approx. cost per reported install |
|---|---:|---:|---:|
| GDM AP1 | 790 | ₹1,277.01 | ₹1.62 |
| PurchaseTargeting | 27 | ₹35.00 | ₹1.30 |
| **App campaigns combined** | **817** | **₹1,312.01** | **₹1.61** |
| Demand Gen | 0 | ₹39,902.58 | Not calculable from reported conversions |

These are Google Ads-attributed install signals, not necessarily raw Google Play download totals. Demand Gen had substantial spend and zero reported conversions in this snapshot; attribution may be incomplete, so that does not prove it generated no installs. Its campaign goal was changed on Nov 25, and the reports recommend validating post-change attribution before relying on it.

A GA4 user-level funnel for **Oct 29–Nov 25, 2026** showed **22 of 1,043** users in the named Google Ads app-campaign cohorts later reaching `SubscriptionOpened`—about **2.1% during that reporting window**. The report attributes 21 of those users to GDM AP1 and one to PurchaseTargeting. This event means a subscription page was reached; it does **not** prove that a user intentionally checked the price or completed a purchase. The cohort also did not have a full 30-day follow-up period.

The reports include other date ranges and snapshots with different totals. Comparisons should use matching dates, account time zone, campaign filters, attribution definitions, and conversion events.

## What is not yet measurable

The available reports do not provide a verified count of new paid subscribers. Consequently, **actual cost per paid subscriber cannot yet be calculated**.

- **Cost per reported install** = campaign spend ÷ Ads-reported install signals.
- **Cost per paid subscriber** = campaign spend ÷ unique new paid subscribers attributed to the same campaign and install cohort.
- **Install-to-paid rate** = unique new paid subscribers ÷ unique first opens in the same cohort and follow-up window.

Do not divide campaign spend from one date range by subscription-page users from another. Do not treat page opens, trial starts, or event counts as paid subscriptions.

For illustration only, if app-campaign install acquisition stayed near ₹1.61, the hypothetical cost per paid subscriber would be about ₹161 at a 1% install-to-paid rate, ₹80 at 2%, or ₹32 at 5%. These are not observed results; the reported 2.1% page-reach figure is not a paid conversion rate.

To set an economically sound maximum subscriber-acquisition cost, calculate net subscriber value from actual receipts over time, minus platform fees, refunds, and relevant variable costs. Subscription prices, billing periods, trial terms, retention, and net receipts are needed before recommending a numeric target.

## Recommended actions, in order

### 1. Verify the zero and instrument real purchases

The team reports that plan selection and checkout work. Do not redesign that flow without evidence of a problem, but verify the complete purchase once with an authorized test account and check purchase records—not analytics alone.

1. Check Google Play Console and the subscription/payment backend for orders, active subscriptions, and failed purchases.
2. Verify the subscription product, base plan, price, and country availability.
3. Complete a test purchase; confirm the app unlocks the paid content and the purchase is recorded and acknowledged.
4. Verify that analytics records a distinct, validated `purchase_completed` event with product, price, currency, and a transaction identifier; deduplicate repeated reports of the same transaction.
5. Keep First Open, deliberate plan-page requests, page displays, plan selections, checkout starts, trial starts, and completed purchases as separate events.

If Play Console/backend records confirm zero but analytics also reports zero, proceed as a genuine conversion problem. If purchase records exist but analytics does not, fix measurement before making campaign decisions.

### 2. Keep campaign spend controlled

- Hold further Demand Gen budget increases until First Open and paid-subscription attribution are verified. Set a spend cap approved by the business owner; consider constraining the high-spend campaign while measurement is unresolved.
- Compare GDM AP1 and PurchaseTargeting using verified paid subscribers and subscriber value, not only installs. Both were flagged for overlapping app-campaign traffic.
- Do not rely on Search-1 as a growth source until its no-delivery status is investigated.
- No target paid-subscriber cost or total spend cap is present in the reports, so a specific budget increase or reduction cannot be responsibly prescribed.

### 3. Improve the subscription page without rebuilding the app UI

The subscription page is the editable surface. Make its value and terms obvious immediately:

- State what the subscription unlocks **today**, including the current levels/content covered.
- Explain the practical benefit and who it is for; distinguish paid access from what is already free.
- Show the exact price, billing period, and any trial, renewal, or cancellation terms clearly.
- Use a direct call to action such as “View plans” or “Unlock [specific current content]” rather than a vague “Go Premium.”
- Use only accurate claims. Mention new or upcoming levels as a benefit only when availability and delivery are dependable.
- Keep the purchase voluntary: no surprise paywall, false urgency, hidden terms, or obstructed close option.

Example copy structure (replace placeholders only with verified facts):

> **Unlock [specific levels or learning content]**  
> Get access to [specific benefit available now]. [Price] per [billing period].  
> **View plans**

Do not assume discounts or a free trial are the answer. If the unit economics permit it, test one clear introductory offer and state when billing begins. A trial start is not a paid subscription; track its later conversion separately.

### 4. Learn why users decline before running many tests

Because the observed pricing-page cohort is small, running several A/B tests at once is unlikely to be informative. First speak with a small number of users who reached the offer but did not buy, using an appropriate, consented contact channel. Ask neutral questions:

- “What did you expect the subscription to include?”
- “Was anything unclear about the plans or price?”
- “What was the main reason you decided not to subscribe?”
- “What would need to be true for this to feel worthwhile?”

Where possible, observe target users using the app without coaching them. Watch whether they understand its benefit, experience the current levels, find the offer voluntarily, and understand the price. Avoid leading questions or asking only whether they like the app.

### 5. Use existing levels and messaging to demonstrate value

No new product feature or app UI redesign is required for the first tests:

- Explain the value of the existing levels on the subscription page and in ads/store-listing copy.
- When new levels are actually released, announce what is new through existing consented channels, if available. Invite users to try the content rather than pressuring them to subscribe.
- Align the ad promise, Play Store listing, current app experience, and subscription offer. Do not attract installs with benefits the product does not currently provide.
- Aim messaging at the actual purchaser. If children use the app but parents pay, make the educational benefit and subscription terms clear to parents and follow applicable child/privacy and platform requirements.

### 6. Diagnose the funnel before changing the offer again

Measure unique users in one install cohort through:

**First Open → meaningful app use → deliberate plan-view request → plan selected → checkout started → verified paid subscription**

A plan-page visit should count as intentional only when the user deliberately asks to see plans. If the page also opens automatically, record that separately.

Use the largest loss point to choose the next action:

| Observed drop-off | First area to investigate |
|---|---|
| Few users complete a meaningful first action | Onboarding, ad-to-app promise match, or first-session value |
| Users experience value but rarely request plans | Clarity of paid benefits and relevance of the offer |
| Users view plans but do not select one | Price, perceived value, trust, or unclear terms |
| Users select a plan but do not start checkout | Plan presentation or perceived commitment |
| Users start checkout but do not complete payment | Payment errors, product availability, or checkout friction |

Change one meaningful variable at a time. With few visitors, use interviews and sequential tests; do not interpret small fluctuations as proof of a winner.

## Short-term execution plan

### First few days

- Verify zero purchases against Play Console/backend and run one authorized end-to-end test purchase.
- Confirm the separate analytics events for deliberate plan requests and verified purchases.
- Review the current subscription-page text, available levels, pricing, and terms for clarity and accuracy.
- Freeze budget increases while validating Demand Gen attribution; use only an owner-approved controlled spend limit.

### Following one to two weeks

- Interview or observe a small group of relevant non-buyers and first-time users.
- Update subscription-page wording based on observed confusion or objections.
- Align campaign creative and Play Store messaging with the actual current product and subscription.
- Review the same cohort through the measured funnel. Avoid splitting limited traffic across numerous experiments.

### After the first verified purchases

- Confirm that purchases repeat and are attributed to the correct cohorts/campaigns.
- Calculate cost per paid subscriber and compare it with net subscriber value.
- Scale only the campaign and offer that produce repeatable paid outcomes within the approved acquisition-cost limit.

## Weekly scorecard

Report by campaign, creative, and install cohort using one consistent reporting window:

- Spend and unique First Opens
- Cost per reported install
- Users completing a meaningful first app action
- Deliberate plan requests and rate among new users
- Plan selections and checkout starts
- Verified new paid subscribers and cost per paid subscriber
- Subscription revenue, trial-to-paid conversion, renewals, cancellations, and refunds

## Source documents

- `analytics-report/google-ads-performance-improvement-plan.md`
- `analytics-report/google-ads-install-to-subscription-page.md`
- `analytics-report/google-ads-last-30-days-comparison.md`
- `analytics-report/google-ads-november-2026-report.md`
