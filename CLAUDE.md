# Football Analytics — Research Project

This Claude Code project conducts feasibility and market research for a new UAE-incorporated football analytics venture.

## Working Context

The business context lives in `context/company-brief.md`. **Read it before doing substantive work in this project.**

## Agents

- `sports-market-researcher` — the specialist researcher for this project. Use for any market, competitor, business model, partnership, regulatory, or GTM question. Defined in `.claude/agents/sports-market-researcher.md`.

Invoke via `@agent-sports-market-researcher` or by asking the main session to delegate.

## Output Conventions

- All research artifacts go to `research/output/`.
- Canonical deliverable: three-file pack — `research.json`, `research.md`, `feasibility-report.pdf`.
- Do not overwrite existing outputs; add an ISO date suffix if re-running (e.g., `research-2026-04-19.json`).

## Style for This Project

- Cite sources with URLs for every factual claim.
- Flag assumptions inline with *[assumption]*.
- When in doubt about scope, prefer depth on competitors and business model over depth on product specifics.
- Prefer concrete recommendations (named candidates, specific numbers) over generic advice.
