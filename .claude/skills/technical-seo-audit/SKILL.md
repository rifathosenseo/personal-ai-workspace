---
name: technical-seo-audit
description: Technical SEO audit of a website - crawlability, indexation, site structure, canonicals, redirects, schema, Core Web Vitals, and mobile usability, delivered as a prioritized fix list with evidence. Use when auditing why a site is not indexing or ranking, or before a redesign or migration. Do not use for GBP/Maps work (use local-seo) or for keyword/content planning.
---

# Technical SEO Audit

Find the technical problems that stop Google from crawling, indexing, and ranking a site - and turn them into a fix list ordered by impact, not a raw tool export.

## Required Inputs

- **Website URL** and platform (WordPress, Shopify, custom, etc.)
- **Access available:** Search Console, GA4, crawl tool (Screaming Frog, Ahrefs Site Audit), or public-only
- **Known symptoms:** traffic drop, pages not indexing, migration, redesign, penalty concern
- **Priority pages/services:** the pages that make the business money

If access is missing, audit what is public, mark the rest "not verified", and never present a guess as a finding.

## Audit Areas

1. **Crawlability:** robots.txt rules, blocked resources, crawl budget waste (facets, parameters, thin archives), sitemap accuracy and submission, orphan pages.
2. **Indexation:** indexed vs submitted pages, noindex mistakes, canonical tags (self-referencing, duplicates, wrong targets), soft 404s, duplicate content and URL variants (www, trailing slash, parameters).
3. **Redirects and errors:** 404s with backlinks or traffic, redirect chains and loops, 301 vs 302 misuse, broken internal links.
4. **Site structure:** click depth to money pages, internal linking, breadcrumbs, URL readability, pagination.
5. **On-page technical:** title/meta duplication and truncation, H1 structure, image alt text and weight, hreflang if multi-language.
6. **Schema:** LocalBusiness, Service, FAQ, Review, Breadcrumb - present, valid, and matching visible content. Never mark up content that is not on the page, and never add fake reviews or ratings.
7. **Performance:** Core Web Vitals (LCP, INP, CLS) on real priority pages, mobile usability, HTTPS and mixed content.

## Decision Rules

- Fix indexation blockers before speed tweaks; a fast page Google cannot index earns nothing.
- Every finding needs evidence: the URL, what was observed, and the source (crawl, Search Console, live check) with date.
- Prioritize by business impact: money pages first, then pages with traffic or backlinks, then the rest.
- Recommend the smallest safe fix. Flag anything needing a developer, a redirect map, or client approval before it is done.
- Before any migration or redesign, require a full URL inventory and redirect map; no launch without it.

## Output

```text
Score: X/10 (crawl / index / structure / schema / performance)
Critical fixes (blocking indexation or revenue pages)
Important fixes (hurting rankings or user experience)
Minor fixes (cleanup)
Each fix: problem, evidence URL, exact fix, owner, effort
Not verified: what could not be checked and why
```

## Quality Check Before Delivery

- [ ] Every finding has an evidence URL and source
- [ ] Critical vs minor is justified by impact, not tool severity labels
- [ ] No recommendation breaks existing rankings (redirects, canonicals, URL changes checked)
- [ ] Unverified areas are stated plainly

## Example

**Ask:** "Audit this med spa website, service pages stopped indexing."
**Do:** check robots.txt, sitemap, canonicals, and Search Console coverage for the service pages first; deliver the scored fix list with evidence, critical indexation blockers at the top.
## Related Skills

- `local-seo` for GBP/Maps and local rankings
- `ai-visibility-audit` for AI citation gaps found during the audit
- `seo-reporting` to report fixes and their effect to the client
