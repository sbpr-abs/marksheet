# Google Ads performance report — November 2026

**Prepared:** November 26, 2026  
**Account:** GD Math  
**Reporting status:** Month in progress; current Campaigns-table date range is Nov 1–26, 2026.

## Executive summary

- The latest, consistent Nov 1–26 Campaigns-table view shows **817 Google Ads conversions/install signals** across the four active campaigns: GDM AP1 **790**, PurchaseTargeting **27**, Search-1 **0**, and Demand Gen **0**.
- Demand Gen generated the most traffic and spend, but had **0 attributed conversions** in that table. On Nov 26 specifically it also showed 0.
- GDM AP1 and PurchaseTargeting are App campaigns, are flagged for overlapping traffic, and account for all 817 reported conversions in this view.
- A previous Demand Gen month-to-date view showed lower figures. It is retained below as a reconciliation note; the newer Nov 1–26 table is the best current same-period comparison because its campaign rows sum to the account totals.

## November 1–26 campaign table

| Campaign | Type | Impressions | Clicks | Cost | Conversions | Installations (Ads-reported) | CTR | Avg. CPC |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| **GDM AP1** | App installs | 116,986 | 3,262 | ₹1,277.01 | **790** | **790** | 2.79% | ₹0.39 |
| **PurchaseTargeting** | App installs | 6,864 | 149 | ₹35.00 | **27** | **27** | 2.17% | ₹0.23 |
| **Search-1** | Search | 0 | 0 | ₹0.00 | **0** | **0** | — | — |
| **Demand Gen – 2026-11-13** | Demand Gen | 361,020 | 17,003 | ₹39,902.58 | **0** | **0** | 4.71% | ₹2.35 |
| **Total** |  | **484,870** | **20,414** | **₹41,214.59** | **817** | **817** | **4.21%** | **₹2.02** |

In the inspected Nov 1–26 table, the conversions and installations columns match. These are Google Ads-reported, attributed install signals—not raw Google Play download totals.

### Demand Gen daily snapshot — Nov 26

A separate ad-row view for Nov 26 showed **50,784 impressions, 1,283 clicks, ₹8,660.67 cost, and 0 conversions**. This is **one day**, not a second month-to-date total. Daily summary values varied slightly while the UI refreshed.

## Why an earlier Demand Gen result was different

An earlier Campaigns-table snapshot for Nov 1–26 showed Demand Gen at **309,477 impressions, 15,087 clicks, ₹28,738.81 cost, and 0 conversions**; Change History showed **₹28,836.04**. These figures differ from the newer same-date Campaigns table above (**361,020 impressions, 17,003 clicks, ₹39,902.58**). The older figures are retained for audit context, but are **superseded for this report** by the newer table, whose campaign rows reconcile to its account totals (484,870 impressions, 20,414 clicks, ₹41,214.59 cost, 817 conversions). Do not combine figures from the two snapshots or add the Nov 26 daily row to a month-to-date total.

## Install attribution and conversion status

- The account conversion action **Downloads – First open** was previously confirmed as **Active** and **Primary**. Demand Gen’s campaign-specific goal was changed to **GD Math – First Open** on Nov 25.
- In the current Nov 1–26 campaign table, **GDM AP1: 790**, **PurchaseTargeting: 27**, **Search-1: 0**, and **Demand Gen: 0** conversions/install signals.
- The Google Ads account also showed one install for Nov 26 credited to GDM AP1, not Demand Gen. This daily figure is included in the relevant campaign period and is not an additional month-to-date install.
- A separate conversion report showed **1,000 account-wide First Open conversions for Oct 26–Nov 24**. That date range includes October and is not a November-only total or Demand Gen-specific result.
- An older export for Oct 25–Nov 23 showed 1,001 conversions (GDM AP1 953; PurchaseTargeting 48; Demand Gen 0; Search-1 0). Its date range also includes October, so it is not the source for the November table above.
- Insights/review screens reported different GDM AP1 counts for Nov 18–24 (223 vs. 229). Use the latest consistently filtered Campaigns-table view for the current snapshot, and reconcile exports before finalizing the month.
- The GA4 Traffic acquisition view previously reviewed ended Nov 24, before the Demand Gen goal change; it cannot validate the post-change Demand Gen attribution.

## Campaign settings and account context

- Demand Gen daily budget: **₹15,000/day**, raised from **₹2,500/day** on Nov 25 at 8:42 p.m. IST. Its ad links to Google Play. Account auto-tagging is on.
- GDM AP1 and PurchaseTargeting were each shown with **₹50/day** budgets and flagged for overlapping app-campaign traffic; GDM AP1 was also limited by budget.
- Search-1 showed **₹50/day** and no delivery in the inspected view. Example broad-match keywords included “online math,” “math worksheet,” “math tuition,” “Sudoku,” “CBSE math,” “fun math apps,” and “math app.”
- Billing Summary on Nov 26 showed **November net cost −₹13,457.50**, **payments ₹0**, and **available funds ₹15,337.70**, while also showing a red **“Balance exhausted”** warning. Confirm the balance calculation before relying on that figure as spendable cash.
- Promotions showed a Demand Gen-only credit of **₹60,000 granted**, **₹35,592.46 spent (59.32%)**, and an expiry date of **Nov 27, 2026**. The arithmetic remaining credit is **₹24,407.54**; Billing Summary separately showed ₹24,273.33 from the promotion balance, a ₹134.21 view discrepancy.
- Campaign media cost, promotional credits, adjustments, payments, and net billing cost are different measures. Do not equate net billing cost with campaign spend.

## Reporting cautions

1. This is a snapshot through Nov 26, not a finalized Nov 1–30 report; campaign metrics and conversion counts can update.
2. Prefer one date range, one account time zone, one campaign scope, and one conversion-action definition when comparing views.
3. Google Ads conversions are attributed outcomes, not raw store downloads. Zero attributed conversions does not prove that no installs occurred.
4. `SubscriptionOpened` is a subscription-page event, not proof of a completed paid subscription. Keep page opens, First Opens, and purchases separate.

## Recommended follow-up

- After Nov 30 and after conversion processing catches up, export all campaigns for Nov 1–30 with consistent filters and include both **Installs** and **Conversions by conversion action**.
- Segment Demand Gen by **Downloads – First open** to validate any post-Nov 25 attribution.
- Reconcile campaign-table spend with Change History and Billing before publishing the final month total.
- Track completed paid subscriptions with value/currency before optimizing campaigns toward paid subscribers or scaling budgets.
