---
name: seo-geo-sources
description: Pre-writing research for SEO/GEO blog articles - AI visibility audit (ChatGPT, Perplexity, Google AI Overview), competitor article analysis, user question mining, expert quote gathering, social trend scanning, and statistics harvesting, output as structured Blog Writing Resources. Use when researching sources before writing a blog article. Do not use to write the article itself, and do not use for GBP/local ranking work (use local-seo).
---

# SEO/GEO Blog Sources Collector

The research phase of blog production. Before writing any SEO/GEO article, collect the raw materials systematically: competitive intelligence, user questions, expert quotes, hard data, social proof, and trend signals. Output everything as structured Blog Writing Resources, ready for the writing phase.

## When to Use

- "Research sources for a blog about this keyword"
- "Prepare blog writing resources for this topic"
- "Do a competitive analysis for this keyword before I write"
- "Find data, quotes, and user questions about this topic"

## Required Inputs

Collect, or explicitly mark as missing:

- **Primary keyword(s):** the target search query
- **Blog title:** if decided, or the skill helps refine it
- **Target audience:** who the article is for, and their location if it is a local topic
- **Client/brand:** the business the article is for, so AI citation checks can look for it
- **Output destination:** an existing Blog Writing Resources sheet, a new sheet, or a document

Never hardcode a spreadsheet ID, client name, or brand in this skill. Ask for the output destination each time, and never invent a statistic, quote, or citation to fill a quota.

## Sources

| Source | Usage |
|---|---|
| Google Search | SERP analysis, competitor articles, People Also Ask questions |
| ChatGPT | AI visibility check - which brands/sources does it cite? |
| Perplexity | AI visibility check - which brands/sources does it cite? |
| Google AI Overview | AI visibility check on the SERP itself |
| AnswerSocrates | User question mining |
| Reddit | User pain points, authentic discussions |
| YouTube | Video content trends, title format research |
| X / Twitter | Expert opinions, trend signals |
| LinkedIn | Expert quotes, industry insights |
| Google Sheets | Output: Blog Writing Resources |
| Google Docs (optional) | Full research brief export |

## Safety Rules

- **Read-only on all platforms** - no posting, commenting, liking, or engaging.
- **Respect each platform's rules and rate limits.** If a platform blocks or rate-limits access, stop that module and record it as blocked; do not work around the block.
- **Keep volume human:** at most about 20 Google searches and about 10 searches per social platform per session, with natural pauses between page loads.
- **Respect robots.txt** and do not scrape pages that disallow it.
- **Quotes:** record short quotes with full attribution and source link; paraphrase long passages. Never present a paraphrase as a verbatim quote.
- **Statistics:** every number needs its source, year, and URL. Prefer primary research over blogs citing blogs. If a statistic cannot be verified at its source, leave it out.

## Research Pipeline (6 Modules)

### Module 1: AI Visibility Audit

Ask ChatGPT, Perplexity, and Google AI Overview the same buyer-style question for the keyword (for example, "What are the best options for this in 2026?").

**Output fields:**
- AI engines checked (ChatGPT, Perplexity, Google AI Overview), with date
- Brands/products and sources cited by each engine
- Is the client/brand mentioned? (Y/N, per engine)
- Citation gap analysis: what the client offers that no cited source mentions

### Module 2: User Question Mining

Collect real questions from AnswerSocrates (question clusters), Google People Also Ask (expand the boxes), and Reddit (top discussion threads from the past year).

**Output fields:**
- 15-20 user questions, grouped by type (what, how, why, which, can) - these become H2 heading candidates
- Pain points from Reddit, in users' own framing
- Question categories (definition, comparison, how-to, troubleshooting)

### Module 3: Competitor Article Analysis

Open the top 5 organic results for the keyword. For each, record: URL, title, estimated word count, H2 headings, products/services covered, comparison table (Y/N), FAQ (Y/N), methodology (Y/N), unique angles, and weaknesses.

**Output fields:**
- Top 5 competitor URLs with titles
- Common H2 patterns across competitors
- Products/services every competitor mentions
- Content gaps: what nobody covers - our opportunity
- Format analysis (table, FAQ, video, word count)

Use competitor structure as research, never as a template to copy. The article must have its own angle and evidence.

### Module 4: Data & Statistics Harvesting

Search for the keyword plus "statistics", "market size report", "survey results", and "benchmark data" for the current and previous year.

**Output fields:**
- 8-12 citable statistics, each with source, year, and URL
- Market size / growth data and adoption numbers where relevant
- Source credibility rating (primary research or major analyst = high, blog = low)

### Module 5: Expert Quote Collection

Find quotable opinions from recognized experts on X/Twitter and LinkedIn.

**Output fields:**
- 5-8 expert quotes with full attribution: name, title, company, credentials
- The quote, marked verbatim or paraphrased
- Source link for every quote

### Module 6: Social Media Trend Scan

Scan X/Twitter for high-engagement posts from the past 3 months, YouTube's top videos by view count, and Reddit's most upvoted recent threads.

**Output fields:**
- Top viral posts with engagement data and the hook formula that worked
- Trending content angles and audience sentiment summary
- YouTube title patterns that earn views

## Decision Rules

- A blocked or rate-limited platform ends that module; record it as blocked and continue with the others. Never work around a block.
- Quotas are targets, not licenses to invent. Fewer verified items beat a full list with guesses.
- Prefer primary sources over aggregators; a statistic traced to its original study outranks five blogs repeating it.
- Competitor structure is research, not a template. If every competitor covers the same angle, the gap is the article.
- If the keyword's intent is transactional and local, flag it: a service page may serve the business better than a blog post.

## Output Format

One row per keyword researched, with these columns:

```text
A: Target Audience / Segment
B: Primary Keywords
C: AI Visibility Report
D: User Questions (AnswerSocrates + PAA + Reddit)
E: SERP Intent Classification
F: Top Competitor Articles (URLs + analysis)
G: Statistics & Data Points
H: Expert Quotes
I: Social Media Trends
J: Recommended Blog Title
K: Recommended H2 Structure
L: Content Gaps (our unique angle)
```

For complex articles, also export a full research brief document containing all 6 modules' findings.

If no output sheet is provided or accessible, deliver the same structure as a document or table in the reply and say plainly that it was not written to a sheet.

## Quality Checks

Before marking research complete:

- [ ] AI visibility checked on 3 engines, with date recorded
- [ ] 15+ user questions collected
- [ ] 5 competitor articles analyzed
- [ ] 8+ data points, each verified at its source with year and URL
- [ ] 5+ expert quotes with attribution and source links
- [ ] Social trends from 3+ platforms
- [ ] Content gaps identified (our unique angle for the article)
- [ ] Recommended title and H2 structure included
- [ ] All findings recorded in the output destination, or the blocker stated plainly
- [ ] Nothing invented: no statistic, quote, or citation without a source

## Example

**Ask:** "Research sources for a blog about Botox cost in Dallas for our med spa client."
**Do:** confirm audience, client brand, and output sheet; run all 6 modules for that keyword and city; deliver the completed Blog Writing Resources row with AI citation gaps, real user questions, competitor gaps, verified statistics, attributed quotes, and a recommended title and H2 structure.
## Related Skills

- `ai-visibility-audit` to measure the brand before researching content
- `local-seo` when the topic is a local service page, not a blog
