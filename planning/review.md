# Markdown File Review

Reviewed on 2026-04-19. Covers the four `.md` files in the project:

1. `README.md`
2. `CLAUDE.md`
3. `context/company-brief.md`
4. `.claude/agents/sports-market-researcher.md`

---

## Overall Assessment

The documentation set is well-structured and intentional. Each file has a clear job: README for human onboarding, CLAUDE.md for project memory, the brief for business context, and the agent file for the researcher's contract. The output contract (JSON + MD + PDF) is specified in enough detail that a well-behaved agent can execute without further clarification.

The main weaknesses are (a) unresolved `TBD` values in the brief that block a first run, (b) minor cross-file inconsistencies, and (c) drift risk between documents that describe the same conventions in slightly different words.

---

## File-by-File Notes

### `README.md`

Strengths:
- Prerequisites, folder structure, and run instructions are concrete and copy-pasteable.
- "Iteration Tips" and "Expanding the Team Later" give the reader a realistic sense of how the project evolves.
- Scope reminder at the bottom reinforces the "competitors and business model, not product specs" focus.

Issues:
- Folder name in the tree (`football-analytics-research/`) does not match the actual folder name (`Research/`). Rename the tree or the folder.
- Prerequisite line says "Opus 4.6 access" but today's environment advertises Opus 4.7. Either widen to "Opus 4.6+" or update to 4.7.
- Option A's prompt template does not mention the `@agent-sports-market-researcher` shortcut that `CLAUDE.md` advertises. Pick one invocation style and reference it consistently.
- The date-suffix convention for re-runs is documented in `CLAUDE.md` but not in the README, even though the README is the more likely entry point for a new contributor.

### `CLAUDE.md`

Strengths:
- Short, high-signal, and focused on the few conventions that matter.
- Source-citation and `[assumption]` flags are explicit rules, not aspirations.
- Prioritizes depth on competitors and business model — matches the agent file.

Issues:
- "Do not overwrite existing outputs; add an ISO date suffix" is a useful rule, but the agent file never restates or enforces it. The researcher could silently overwrite on a second run.
- Slight redundancy with the README on output conventions and agent invocation — acceptable, but watch for drift on future edits.

### `context/company-brief.md`

Strengths:
- Honest use of `TBD` markers makes incomplete state obvious.
- Non-Negotiable Constraints section is load-bearing: minors, health data, UAE base.
- Out-of-Scope list is crisp and will help the researcher resist drift.

Issues (blockers for a first run):
- `Working Name` is still `TBD`.
- `Specific entity type` is still `TBD` — but the README tells founders to leave this to the researcher. These two signals conflict. Either (a) mark it explicitly as "researcher to recommend" rather than `TBD`, or (b) accept that the agent will stop and ask per its Step 1 guardrail.
- `Business model`, `Pricing`, `GTM approach`, `Technical stack` are all "not yet chosen". That is fine — the research exists to decide them — but it would help the agent if the brief stated which of these are genuinely open vs. which have founder hypotheses the agent should stress-test.

Suggested addition:
- A `Version` / `Last updated` line at the top. If founders edit the brief between runs, there is currently no way to know which version produced which research output.

### `.claude/agents/sports-market-researcher.md`

Strengths:
- Role, task, scope guardrails, methodology, output schema, and quality bar are all spelled out.
- The JSON schema is detailed enough to drive a downstream consumer without re-prompting.
- Explicit "Do NOT spend time on" list mirrors the brief's out-of-scope — good redundancy.
- Length target (3,000–6,000 words) with rationale on both ends is unusually disciplined.

Issues:
- Hard-codes a competitor seed list (Hudl, Veo, Pixellot, TrackMan Football, Statsports, Catapult, Playermaker). Useful for bootstrapping but risks anchoring. Consider softening to "at minimum consider, but do not anchor on".
- `model: opus` in the frontmatter is version-ambiguous. If 4.7 is the intent, name it.
- Pandoc command assumes `Helvetica` is installed system-wide. On macOS this is safe; on a Linux CI runner it is not. If the project ever runs outside macOS, the font should be parameterized or substituted.
- Step 1 says "stop and ask the user" if the brief is ambiguous, but does not specify what counts as "materially affects the research". Given that the brief has multiple `TBD`s today, the researcher may stop immediately on first run. Consider listing which TBDs are agent-answerable vs. founder-answerable.
- The file does not restate the `CLAUDE.md` rule about ISO-suffixing re-runs. If the agent is the one writing files, the rule should live here too.
- Tools list includes `Bash` (for pandoc) but no guidance on what Bash should and should not be used for. A single sentence ("Bash is for pandoc invocation and filesystem checks only") would reduce footgun risk.

---

## Cross-File Issues

| Issue | Files | Suggested fix |
|---|---|---|
| Folder name mismatch (`football-analytics-research/` vs `Research/`) | README | Rename the tree in README |
| Re-run ISO-suffix convention only in `CLAUDE.md` | CLAUDE.md, agent | Restate in the agent file; researcher is the writer |
| Agent invocation phrasing differs | README, CLAUDE.md | Pick one canonical phrasing |
| Opus version ambiguity | README, agent | Standardize on a minimum version |
| Out-of-scope list duplicated between brief and agent | brief, agent | Acceptable; note that edits must propagate to both |
| No versioning on the brief | brief | Add `Last updated: YYYY-MM-DD` |

---

## Blockers Before First Run

1. Decide whether `Working Name` stays `TBD` or gets a codename. If it stays `TBD`, the agent's Step 1 guardrail will likely trigger a stop-and-ask.
2. Clarify that `Specific entity type` is intentionally left for the researcher to recommend (not an oversight).
3. Confirm the target Opus version and align the README and agent frontmatter to it.

---

## Recommendations (Prioritized)

1. **Unblock the brief.** Either fill `Working Name` or replace it with an explicit "Codename: deferred — use 'Project X' in outputs". Mark `Specific entity type` as "researcher to recommend".
2. **Move the ISO-suffix rule into the agent file.** The writer should own the rule.
3. **Add a `Last updated` line to the brief.** Enables traceability between brief version and output.
4. **Disambiguate the Opus version** in both README and agent frontmatter.
5. **Fix the folder-name mismatch** in the README tree.
6. **Soften the competitor seed list** in the agent file to reduce anchoring.
7. **Add one sentence on Bash scope** to the agent file.

None of these are expensive. Items 1–3 are worth doing before the first run; items 4–7 can be batched into a single cleanup edit.

---

## Resolutions (2026-04-19)

Applied after the review, in the same session:

- **Brief TBDs filled** — `Working Name` set to *Project Midfield* (codename); incorporation default set to **ADGM** with sourced rationale and alternatives. Added *Last updated* line and an *[suggestion]* flag convention.
- **Competitor seed file created** at `context/competitor-seed.md` — ~25 web-verified entries grouped by segment, each with a source URL and a "known gaps" section. Dated 2026-04-19.
- **Agent file updated** — Step 1 now references both `company-brief.md` and `competitor-seed.md`, defines what "materially affects the research" means, and instructs the agent to validate *[suggestion]* values rather than stop on them. Hard-coded competitor names replaced with a pointer to the seed file. Added an explicit file-naming rule (ISO date suffix on re-runs) plus a one-line Bash scope note.
- **README updated** — folder tree renamed to `Research/`, `cd` commands corrected, Opus requirement widened to "4.6 or later" (user set to 4.7), `@agent-sports-market-researcher` shortcut documented, re-run date-suffix convention added as its own section, `competitor-seed.md` and `planning/` added to the folder structure.

Items 1–3 (unblockers) and items 4–7 (cleanup) from the recommendations above are now addressed. The brief's remaining intentional unknowns — business model, pricing, GTM, tech stack — are left open by design for the researcher to investigate.
