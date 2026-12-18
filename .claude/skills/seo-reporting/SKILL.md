---
name: seo-reporting
description: Monthly SEO client reporting from Google Search Console, GA4, Google Business Profile, and ranking data - accurate numbers with source and date range, work completed, and next month plan. Use when preparing a client monthly report, weekly update, or results summary. Do not use for doing the SEO work itself (use local-seo or technical-seo-audit).
---

# SEO Client Reporting

Turn raw data into a report a client trusts: what was done, what changed, what it means for calls and bookings, and what happens next.

## Required Inputs

- **Client and website**, report period, and comparison period
- **Data sources available:** Search Console, GA4, GBP insights, rank tracker, call tracking
- **Work completed** this period (from the change log, not from memory)
- **Client format:** their template if they have one; otherwise use `templates/monthly-seo-report-template.md`

If a data source is missing or partial, say so in the report. Never fill a gap with an estimate presented as a real number.

## KPI Order

Report in business order, not vanity order:

1. Calls, direction requests, and messages (GBP actions)
2. Qualified leads, bookings, and form submissions
3. Conversion rate and revenue where tracked
4. Organic traffic and top landing pages
5. Keyword rankings and Maps visibility
6. Impressions and clicks (Search Console)

## Rules

- Every number names its source and exact date range. No source, no number.
- Compare like with like: same period length, note seasonality, holidays, or tracking changes that distort comparison.
- Report drops honestly with a cause investigation, not only wins. A report that hides a drop destroys trust when the client finds it.
- Separate work done from results seen; SEO results lag the work, and the report should say when an effect is expected.
- Rankings are supporting evidence, never the headline. Calls and bookings are the headline.
- Never invent, round up, or cherry-pick a date range to make results look better.

## Output Structure

```text
Executive summary: 3-5 lines, business result first
Key numbers table: KPI, this period, last period, change, source
Work completed this period (dated list)
What the numbers mean (plain language)
Issues found and how they are being handled
Next month plan (priorities with expected effect)
Data gaps: anything missing or unverified
```

## Quality Check Before Delivery

- [ ] Every number has a source and date range
- [ ] Comparison period is fair and stated
- [ ] Drops are reported with a reason or an investigation plan
- [ ] Work list matches the change log
- [ ] Next month plan is specific, not "continue SEO"

## Example

**Ask:** "Prepare the monthly report for this med spa client."
**Do:** pull GBP actions, GA4 leads, Search Console clicks, and rankings for the month vs last month; lead with calls and bookings; list dated work; flag any drop with its likely cause; close with next month priorities.
## Related Skills

- `local-seo` for the GBP/local work being reported
- `technical-seo-audit` for technical fixes and re-audit scores
- `ai-visibility-audit` for AI citation numbers in the report
