# Google Ads install-to-subscription-page report

**Prepared:** 2026-11-26  
**Repository:** `marketing`  
**Requested metric:** Unique users who installed/opened the app from Google Ads and subsequently reached the subscription page.

## Finding

A GA4 user-level funnel for **Oct 29–Nov 25, 2026** shows **1,236 users** with `first_open`; **32** subsequently triggered `SubscriptionOpened` (2.6% across all first-user campaigns). Of these, **22** had a first-user campaign matching a Google Ads campaign: **21 GDM AP1 users** and **1 PurchaseTargeting user**. The named Google Ads campaign cohort was 1,043 users, so 22/1,043 = **2.1%** reached `SubscriptionOpened` during the reporting period.

This is a GA4 first-user-campaign funnel, not a Google Ads conversion count or raw Play download count. It does not identify people by name, and it is not a complete 30-day follow-up cohort. No Demand Gen campaign row appeared in this funnel; that is not proof that Demand Gen generated no installs.

## What the reports show

| Source and period | Reported figure | What it represents |
|---|---:|---|
| GA4 Explore funnel, Oct 29–Nov 25, 2026 | 1,236 `first_open` users; 32 later `SubscriptionOpened` users | User-level sequence; first-user campaign breakdown showed GDM AP1 1,003 → 21, PurchaseTargeting 40 → 1, direct 137 → 9, `(not set)` 56 → 1. |
| GA4, Oct 28–Nov 24, 2026 | 155 `SubscriptionOpened` events | Events across all traffic sources; not a count of unique users or Google Ads-acquired users. |
| GA4 Traffic acquisition by Session campaign, Oct 28–Nov 24, 2026 | 1,248 `first_open` events total | Event count across sources, not a distinct-user cohort. Rows included GDM AP1 (1,022), PurchaseTargeting (43), direct (107), and `(not set)` (76). No Demand Gen row appeared in this report. |
| Google Ads, Oct 26–Nov 24, 2026 | 1,000 account-wide First Open conversions | Account-wide attributed conversion count, not Demand Gen-specific and not a unique-user count. |
| Google Ads, Nov 26, 2026 | 1 install credited to GDM AP1; 0 reported for Demand Gen | Campaign-level result shown for that date; reporting may still update. |

The Google Ads campaign goal was changed to First Open on Nov 25. The GA4 Traffic acquisition report above ends Nov 24, so it does **not** evaluate attribution after that change.

## Interpretation and limitations

- `first_open` is an app event used as an install/first-launch signal; it is not necessarily identical to Google Play's raw download total.
- `SubscriptionOpened` is a page/open event. It does not, by itself, mean a subscription was purchased or paid for.
- The earlier `Session campaign` report was session-scoped and could not establish the user-level overlap. The new funnel uses `first_open` followed by `SubscriptionOpened` and breaks the resulting users down by `First user campaign`.
- The 22-user Google Ads-campaign result is based on GA4 first-user campaign labels (`GDM AP1` and `PurchaseTargeting`). It is not independently reconciled to Google Ads' credited conversions, and it does not include a Demand Gen row in this date range.
- Users who installed near Nov 25 had little time to reach the page before the report ended; treat 2.1% as an in-period rate, not a mature 30-day conversion rate.
- Dividing 155 subscription-page events by 1,000 Ads conversions would be invalid: the date ranges differ, the sources/attribution differ, one figure is events and the other is conversions, and neither supplies the required user-level intersection.

## Method and next checks

The GA4 Explore funnel uses Step 1 `first_open`, followed by Step 2 `SubscriptionOpened`, with the breakdown `First user campaign`, for Oct 29–Nov 25, 2026. The saved exploration is named **First Open to Subscription Page (Oct 29-Nov 25)**.

For a mature comparison, rerun the same funnel after allowing a fixed follow-up window (such as 30 days) for each install cohort. Confirm both events come from the same Firebase/GA4 app stream and verify Google Ads/Firebase linking and post-Nov 25 Demand Gen attribution. Check campaign/source attribution before treating any campaign row as a complete Ads-attributed install total.

For a paid-subscription conversion metric, use a separate completed purchase/subscription event with value and currency; `SubscriptionOpened` only indicates that the subscription page was reached.
