# GD Math — Google Ads Subscription Retargeting Draft

**State:** Preparation draft only. This document is not a Google Ads campaign and has not been published or enabled.  
**Launch instruction:** Do not run until audience eligibility, budget, conversion tracking, billing disclosures, and final campaign settings are approved.

## Campaign objective

Re-engage eligible adult parents/guardians whose household has GD Math installed but no active paid subscription, and invite them to review full-access plans. The campaign should promote a voluntary parent purchase, not target children directly.

## Recommended campaign configuration

| Setting | Proposed value | State / notes |
|---|---|---|
| Campaign name | `GD Math | Parent Subscription Retargeting | India` | Proposed |
| Google Ads campaign type | App campaign for engagement / re-engagement, if available and eligible for the linked Android app | Must be confirmed in account |
| Geography | India | Supplied by owner |
| Languages | English plus owner-selected Indian languages | Needs selection; “all native languages” is not a usable language list |
| Audience | Consented, eligible adult parent/guardian app users with no active subscription | Do not derive audience from children’s personal data or individual child performance |
| Exclusions | Existing paid subscribers; ineligible/underage users; any audience not permitted by Google Ads policy | Must be implemented and verified before launch |
| Destination | In-app deep link to the plan page, if tested; otherwise an appropriate app-open destination | Deep-link URI and fallback need owner confirmation |
| Primary business conversion | Verified completed paid subscription with value/currency | Must be present, tested, and deduplicated before using as the optimization goal |
| Interim measurement | Deliberate plan-view request, plan selection, checkout start; report separately | These are funnel events, not paid subscriptions |
| Budget | **Unset** | Requires explicit owner-approved daily/monthly cap; no amount was provided |
| Bidding | Set only after the account’s available engagement/purchase options and event volume are checked | Do not treat a plan-page open as a purchase or revenue signal |
| Start / status | Draft or paused; never enabled | User explicitly requested that the campaign not be run |

## Audience and child-safety gate

GD Math is for children ages 2–10, while parents make the purchase. Before creating a remarketing list, verify that:

1. The audience represents eligible adult parents/guardians—not children merely using the app or a child’s device.
2. Required consent and the platform’s policies for child-directed apps, app-user audiences, and personalized advertising are satisfied.
3. Paid subscribers are reliably excluded, and the audience meets Google Ads minimum-size and eligibility requirements.
4. No child name, child-level performance, or other personal child data is sent to Google Ads or used for ad personalization.

If a policy-compliant adult audience cannot be established, do not run individual app-user retargeting. Use parent-oriented contextual or other permitted targeting instead.

## Creative asset and copy

**Primary image:** `generated/gd-math-parent-retargeting-v2.png` (1080 × 1350, 4:5). It is a parent-focused concept illustration with the supplied features and prices. It is not a screenshot of the actual app; replace or supplement it with approved real gameplay screenshots/video before launch if available.

**Headline:** Turn math practice into play.  
**Description:** 1,000+ game boards for ages 2–10. Ad-free, with parent controls, progress reports, and multiple profiles.  
**Offer line:** ₹300 for 1 month · ₹600 for 6 months · ₹1,200 for 1 year.  
**CTA:** View plans in GD Math.  
**Destination:** Parent plan page / app deep link (to be confirmed).

Before publishing, confirm the subscription renewal and billing terms. The asset states the supplied plan amounts and periods but does not assume whether they renew automatically. Keep all claims accurate and make the total charge and billing period clear wherever required.

## Measurement checklist

- [ ] Test the in-app destination and fallback on an already-installed device.
- [ ] Confirm event definitions: `first_open`, deliberate `plan_view_requested`, `plan_selected`, `checkout_started`, and verified `purchase_completed`.
- [ ] Verify completed purchases against Play Console/backend records and deduplicate by transaction.
- [ ] Import the paid-purchase event/value into Google Ads only after it is validated.
- [ ] Confirm campaign cost, audience, attribution window, and purchase cohort use matching dates and definitions.
- [ ] Report installs and plan-page opens separately from completed paid subscriptions.

## Owner inputs required before Google Ads setup can be completed

1. Explicit daily or monthly budget cap for this new retargeting test.
2. Confirmation of the account in which to create the campaign and access to its campaign editor.
3. Evidence that the non-subscriber audience is a permitted adult parent/guardian audience, its size, consent basis, and verified subscriber exclusion.
4. Initial campaign languages (for example, English, Hindi, Tamil, Telugu, Bengali, or another selected set).
5. Tested app deep link or fallback destination.
6. Whether each plan renews automatically and the exact billing/cancellation disclosure.
7. Confirmation that `purchase_completed` is implemented and validated, or approval of an explicitly non-purchase interim objective with the understanding that it will not optimize directly for paid subscriptions.

## Non-launch checklist

A campaign can be considered ready only after the above are resolved and the saved state is explicitly **paused/draft**. Do not enable, publish, or start it without a separate owner instruction.
