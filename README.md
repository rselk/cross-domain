# cross-domain

A repeatable workflow for attacking a hard software problem by studying how an unrelated field solves the same dynamic.

1. **Abstract.** Rewrite the problem with zero computing terms: only flows, bottlenecks, contention, decay, signal-to-noise, delayed feedback, with every rate and ratio kept.
2. **Discover.** In a fresh context that sees only that description, list fields that face the same dynamic, excluding computer science, software and business. Each gets a fit score and an unexpectedness score.
3. **Deep dive.** In another fresh context, take the most unexpected field (that still fits) and get the real machinery: mechanisms, equations, feedback loops, trade-offs, failure modes. No metaphors and no mention of software.
4. **Map back.** Reintroduce the software problem and map the foreign mechanism onto the architecture literally, keeping the awkward parts awkward.
5. **Assumptions.** Name the standard software assumptions the new design breaks, and judge whether each violation is a hidden advantage under your constraints.

**Context isolation is the point.** Stages 2 and 3 never see the original problem. If they did, the model would quietly steer back to the standard software answer. Both tools below enforce this.

## Two ways to run it

### A. Script (Claude API)

```bash
pip install -r requirements.txt
ant auth login   # or set ANTHROPIC_API_KEY

python crossdomain.py my-problem.md                      # full run, auto-picks the domain
python crossdomain.py my-problem.md --interactive        # you pick from the list
python crossdomain.py my-problem.md --ban Kafka,Orion    # also keep your system's names out of the abstract
python crossdomain.py --resume runs/<dir> --pick 3       # same abstract and list, try another domain
python crossdomain.py --resume runs/<dir> --domain "beekeeping"   # study a field you name
python crossdomain.py my-problem.md --dry-run            # print every prompt, no API calls
```

Every stage is a separate API call with a brand-new conversation (stage 5 continues stage 4's conversation, since both are supposed to see the problem). Defaults: `claude-opus-5-5`, `high` effort, adaptive thinking, server-side refusal fallback enabled.

Isolation guards:
- After stage 1, the abstract is scanned for computing and business vocabulary (`JARGON` in `crossdomain.py`). If anything is found, stage 1 is asked to rewrite, up to 3 times.
- Before stages 2 and 3 are sent, their inputs are checked again, and also checked for any six-word phrase copied from the original problem. If either check fails, nothing is sent.
- `python crossdomain.py --check FILE` runs the vocabulary scan alone.

Output goes to `runs/<timestamp>-<slug>/` (git-ignored, since it contains your problem): every prompt and answer as markdown, plus `domains/<field>/REPORT.md` with all five stages together.

### B. Claude Code skill

Open this repo in Claude Code and ask for a cross-domain take on a problem (or say "use the cross-domain skill"). The skill in `.claude/skills/cross-domain/SKILL.md` runs the same prompts. Claude does stages 1, 4 and 5 itself and hands stages 2 and 3 to fresh subagents that are given only the rendered prompt and told not to read the repo. It pauses to let you edit the abstract and choose the domain. Run folders use the same layout, so the script can `--resume` a skill run and vice versa.

## Prompts

All the wording lives in `prompts/`, one file per stage. Edit them freely; both tools read them at run time. Placeholders are `{problem}`, `{abstract}`, `{domain}`, `{phenomenon}` and `{deep_dive}`.

## Example

`examples/cache-stampede-run/` is a full run on a cache stampede problem (40 servers, Redis in front of Postgres, bulk price updates). The blind stages picked **mass-claims civil procedure** (US multidistrict litigation, German KapMuG model proceedings). The mapping produced a concrete design: split the narrow "common question" (price) out of the expensive page, let the price job write it directly instead of invalidating, keep stale bodies with an in-entry "pending" marker instead of deleting, coordinate only above a demand quorum, and recover from stuck refreshes in waves. Start with `domains/mass-claims-civil-procedure/REPORT.md`.
