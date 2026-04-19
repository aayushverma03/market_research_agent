# Football Analytics — Research Project

A Claude Code project that runs a feasibility analysis on a new UAE-incorporated football analytics venture. Produces a structured JSON, a markdown report, and a PDF.

## Prerequisites

- **Claude Code v2.1.32 or later** — check with `claude --version`
- **Opus 4.7 access** (Pro or Max plan) — Agent Teams mode requires it
- **Pandoc** (optional but recommended, for PDF generation)
  - macOS: `brew install pandoc && brew install --cask mactex-no-gui`
  - Ubuntu/Debian: `sudo apt install pandoc texlive-xetex`
  - Windows: download from [pandoc.org](https://pandoc.org/installing.html)
- **tmux** (optional, improves Agent Teams experience with per-agent panels)

## Folder Structure

```
Research/
├── .claude/
│   └── agents/
│       ├── sports-market-researcher.md     # The researcher subagent
│       └── business-model-critic.md        # Critic subagent — stress-tests the researcher's output
├── context/
│   ├── company-brief.md                    # Business context (EDIT BEFORE FIRST RUN)
│   └── competitor-seed.md                  # Web-verified competitor starter list (dated)
├── planning/
│   ├── review.md                           # Review notes on project docs
│   ├── launch-plan.md                      # Phased market launch plan (UAE → Saudi → Europe/Asia)
│   └── grintafy-memo.md                    # Compete/partner/acquire decision memo
├── research/
│   └── output/                             # Deliverables land here
├── CLAUDE.md                               # Project memory
└── README.md                               # This file
```

## Before First Run

Open `context/company-brief.md` and:
1. Review the working-name codename (currently set to *Project Midfield*) — change if you have a preferred internal name.
2. Review the ADGM default entity suggestion and either confirm it, overturn it, or leave it as "researcher to validate".
3. Tighten any section where you have sharper info than what's there.
4. Add any non-obvious constraints the researcher should know about (existing founder relationships, capital constraints, etc.).

Also skim `context/competitor-seed.md` — it is a web-verified starter list the researcher will use as a jumping-off point. If you already know of competitors that are missing, add them there before the first run.

The sharper the brief, the sharper the output.

## Running It

### Option A — Simple subagent invocation (recommended for v1)

```bash
cd Research
claude
```

In the session, either prompt in plain language:

> Use the `sports-market-researcher` subagent to produce a feasibility analysis. Read `context/company-brief.md` and `context/competitor-seed.md` first, then deliver the three-file pack to `research/output/`.

…or invoke the agent directly with the shortcut:

> `@agent-sports-market-researcher` produce the feasibility pack — read `context/company-brief.md` and `context/competitor-seed.md` first, then write to `research/output/`.

The researcher will work in an isolated context, do its research, and write the files. When it returns, your main session will have a short synthesis.

### Option B — Agent Team mode (experimental)

Use this when you're ready to add more teammates (critic, regulatory specialist, etc.) and want them to coordinate peer-to-peer.

```bash
export CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1
cd Research
claude
```

In the session:

> Create an agent team to run the feasibility analysis. Spawn one teammate using the `sports-market-researcher` agent. Have it read `context/company-brief.md` and produce the three-file pack in `research/output/`. Once it reports back, synthesize its findings into a short memo for me.

> ⚠️ Agent Teams is experimental. The team lead sometimes declares work done prematurely — if that happens, prompt it to keep going. For a single researcher, Option A is simpler and cheaper.

## Outputs

After a successful run, expect:

| File | Purpose |
|---|---|
| `research/output/research.json` | Structured data. Feed to downstream agents, spreadsheets, or dashboards. |
| `research/output/research.md` | The full report in markdown. Easy to edit. |
| `research/output/feasibility-report.pdf` | Stakeholder-ready PDF. |

If pandoc isn't installed, you'll get an HTML fallback and a message from the researcher. Convert manually with any markdown-to-PDF tool.

### Re-runs

Do not overwrite existing outputs. On each re-run, the researcher appends an ISO date suffix to the filename — for example, `research-2026-04-19.json`, `research-2026-04-19.md`, `feasibility-report-2026-04-19.pdf`. This preserves history so you can diff revisions over time.

## Iteration Tips

- **Researcher drifting into test protocols or CV specifics?** Remind it of the scope guardrails in its agent file — they're explicit but agents drift.
- **Competitor coverage feels thin?** Ask it to re-run only the competitor section. Don't regenerate the whole pack — waste of tokens.
- **Need a second perspective?** Add `.claude/agents/business-model-critic.md` (same YAML format, different system prompt focused on challenging conclusions) and re-invoke in Agent Teams mode so they can debate.
- **Want region-specific deep-dive?** Add a `regulatory-specialist.md` agent focused specifically on UAE PDPL + GDPR + minor data. Keeps the researcher's context clean.

## Expanding the Team Later

When this researcher proves useful (or not), the natural next agents:

- `business-model-critic` — challenges the researcher's business-model recommendations, stress-tests the numbers
- `regulatory-specialist` — deep expertise on UAE PDPL, GDPR, health data, minor data
- `partnership-scout` — surfaces specific partnership candidates with intro paths
- `builder` — consumes `research.json` and produces the actual product spec (the original idea: researcher → builder handoff)

Keep each agent narrow. Narrow agents with clear output contracts are composable; sprawling agents are not.

## Scope Reminder

This project intentionally focuses on **competitors and business model**, not product specs. If you want product-side research later, create a separate agent and a separate project rather than bloating this one.
