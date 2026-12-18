# Strategy - How This Workspace Runs

One rule above all: **research first, change second, measure always.** No task jumps straight to implementation.

## The Order Every Task Follows

```text
1. DISCOVER   Understand the business, goal, budget, and current situation
2. AUDIT      Check what exists today and record the baseline numbers
3. STRATEGY   Decide priorities, channels, keywords, and the 90-day plan
4. EXECUTE    Do approved work only, in priority order, with a change log
5. MEASURE    Compare results against the baseline, with source and dates
6. OPTIMIZE   Keep what works, fix or stop what does not, plan next month
```

If a step is skipped, say why. A plan without a baseline is a guess, and work without measurement cannot be proven.

## Which Skill Runs When

| Task | Skill |
|---|---|
| SEO audit, keyword mapping, GBP/Maps, citations, reviews, AI-search visibility | `local-seo` |
| Client growth plan across website, ads, social, content, CRM, retention | `local-business-growth` (SEO detail inside it follows `local-seo`) |
| My agency, projects, team, SOPs, internal decisions | `business-management` |
| Blog research before writing an article | `seo-geo-sources` |
| Technical problems, indexation, migration, redesign | `technical-seo-audit` |
| Monthly/weekly client report or results summary | `seo-reporting` |
| AI search visibility, ChatGPT/Perplexity citations, AEO/GEO | `ai-visibility-audit` |
| Planning a service, location, or blog page before writing | `content-brief` |

One task, one lead skill. If a task spans skills, the lead skill owns the plan and the other skill owns its part.

## Cadence That Keeps It Correct

- **Weekly:** review tasks - what finished, what slipped, top 3 priorities for next week.
- **Monthly:** performance report for every client (baseline vs now), next month's action plan.
- **Quarterly:** 90-day roadmap refresh - goals, budget, channels, KPIs.
- **Every change:** record it in a change log (what, where, when, why) so results can be explained later.

## KPIs That Matter

Calls, direction requests, qualified leads, bookings, conversion rate, and revenue signals - in that order. Rankings, impressions, and traffic support the story; they are not the story. Every figure in a report names its source and date range.

## Guardrails (Never Break)

- Never invent data, results, reviews, credentials, or proof.
- Never guarantee rankings, leads, or revenue.
- Never buy, incentivize, or gate reviews. Never use spam links or doorway pages.
- Never change a live client website, GBP, or ad account without approval.
- Never commit passwords, API keys, or private client data to this repository.
- Medical/aesthetic claims are sourced or marked for client review before publishing.

## Keeping This Repository Correct

Every push runs the `validate-skills` GitHub Action, which checks that each skill's name matches its folder, descriptions say when to use the skill, no placeholder text remains, no duplicate skill names exist, and no secret-like strings are committed. If the check fails, fix the file before merging or pushing more work.
