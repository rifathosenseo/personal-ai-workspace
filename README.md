# Personal AI Workspace

Personal AI business and project management workspace for **Rifat Hosen** (SEO Service Care) - local SEO, Google Business Profile, and local business growth for medical spas, aesthetics clinics, salons, and other local service businesses.

## Structure

```text
personal-ai-workspace/
|-- CLAUDE.md                  # Who I am, how the AI should work with me
|-- STRATEGY.md                # The order every task follows, cadence, KPIs, guardrails
|-- README.md                  # This file
|-- .gitignore                 # Keeps secrets and client data out of Git
|-- .claude/
|   `-- skills/
|       |-- local-seo/              # Local SEO, GBP, Google Maps, AEO/GEO
|       |-- technical-seo-audit/    # Crawl, indexation, schema, Core Web Vitals
|       |-- ai-visibility-audit/    # AI citations: ChatGPT, Perplexity, Google AI
|       |-- seo-geo-sources/        # Blog research: questions, data, quotes, trends
|       |-- seo-reporting/          # Monthly client reports, sourced numbers
|       |-- local-business-growth/  # Client growth strategy across all channels
|       |-- business-management/    # Internal agency/project management
|       `-- content-brief/          # Service page and blog briefs for writers
|-- templates/                 # Audit, GBP, keyword mapping, monthly report
|-- scripts/
|   `-- validate_skills.py     # Checks every skill stays correct
`-- .github/workflows/
    `-- validate-skills.yml    # Runs the check on every push
```

## Skills

| Skill | When to use it |
|---|---|
| [**local-seo**](.claude/skills/local-seo/SKILL.md) | SEO audits, keyword mapping, GBP/Maps optimization, citations, reviews, AI-search visibility |
| [**local-business-growth**](.claude/skills/local-business-growth/SKILL.md) | A client's complete growth plan: website, ads, social, content, leads, CRM, retention, 90-day roadmap |
| [**business-management**](.claude/skills/business-management/SKILL.md) | Managing my own agency, projects, operations, SOPs, KPIs, and decisions |
| [**seo-geo-sources**](.claude/skills/seo-geo-sources/SKILL.md) | Research before writing a blog: AI visibility, competitor analysis, user questions, statistics, expert quotes, trends |
| [**technical-seo-audit**](.claude/skills/technical-seo-audit/SKILL.md) | Why a site is not indexing/ranking: crawl, canonicals, schema, speed, prioritized fixes |
| [**seo-reporting**](.claude/skills/seo-reporting/SKILL.md) | Monthly client reports: calls and bookings first, every number sourced and dated |
| [**ai-visibility-audit**](.claude/skills/ai-visibility-audit/SKILL.md) | AEO/GEO: is the brand cited by ChatGPT, Perplexity, Google AI - and how to fix the gap |
| [**content-brief**](.claude/skills/content-brief/SKILL.md) | Writer-ready briefs for service, location, and blog pages: intent, structure, proof, compliance, CTA |

Each skill states its required inputs, workflow, working principles, and required deliverables. Skills must never invent data, guarantee rankings/leads/revenue, create fake reviews, or change a live client account without approval.

## Strategy

Every task follows the same order - Discover, Audit, Strategy, Execute, Measure, Optimize - with a weekly review, monthly client report, and quarterly 90-day roadmap. See [STRATEGY.md](STRATEGY.md). Every push is checked by the `validate-skills` GitHub Action so skill names, descriptions, and structure stay correct.

## How to use

Open this repository in Claude Code (or another Agent Skills-compatible tool). `CLAUDE.md` loads automatically, and the skills in `.claude/skills/` are picked up by name and description - ask for the task in plain words, for example: "Audit this med spa's Google Business Profile" or "Make a 90-day growth plan for this salon."

## Rules

- Never commit passwords, API keys, tokens, or private client data. `.gitignore` blocks the common cases; check before every commit.
- Client-facing documents in professional English; explanations to me in simple Bengali.

## Contact

- Email: rifatseo512@gmail.com
- Website: https://rifathosen.mystrikingly.com/
- GitHub: https://github.com/rifathosenseo
