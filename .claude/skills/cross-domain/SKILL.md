---
name: cross-domain
description: Solve a hard software problem by finding how an unrelated field (biology, hydrology, music, law...) handles the same dynamic, then mapping that mechanism back literally. Use when the user asks for a cross-domain or "outside the field" take on a technical problem.
---

# Cross-domain problem solving

Five stages. The point of the exercise is **context isolation**: stages 2 and 3 must run in a context that has never seen the software problem, or the model will quietly steer back toward the standard software answer. You (the main session) know the problem, so you never do stages 2 or 3 yourself. You hand them to fresh subagents, passing only the rendered prompt.

Prompt templates live in `prompts/` at the repo root. Fill a template by replacing each `{name}` placeholder with the value, and change nothing else in the template.

## Setup

1. Get the problem from the user (a file path, pasted text, or the issue they are working on). If it lacks rates, sizes, timings or constraints, ask once for them: the quantities are what make the abstraction useful.
2. Create a run directory `runs/<YYYYmmdd-HHMMSS>-<short-slug>/` and save the problem as `problem.md`. Same layout as `crossdomain.py`, so either tool can resume the other's run.

## Stage 1: Jargon-free description (you do this)

1. Render `prompts/1_abstract.md` with `{problem}` and follow it yourself. Save the result as `1_abstract.md`.
2. Run `python crossdomain.py --check runs/<dir>/1_abstract.md` (add `--ban <name>` for the user's product or system names). If it reports words, rewrite and check again until it prints `clean`.
3. Also reread it yourself: no phrase should be copied from the problem, and nothing should let a reader guess it came from software.
4. Show the user the description. They can edit it before you continue; it is the only thing the next two stages will see.

## Stage 2: Domain discovery (fresh subagent)

1. Render `prompts/2_domains.md` with `{abstract}` = the exact contents of `1_abstract.md`. Save it as `2_domains.prompt.md`.
2. Launch one `general-purpose` Agent. Its prompt is the rendered text, preceded by exactly this preamble and nothing else:

   > Work only from the text below. Do not read, search or list any files in this repository or on disk. You may use web search to check facts. Return the candidate list as a markdown numbered list, most unexpected first, with domain, phenomenon, mechanism_hint, fit and unexpectedness for each.

   Do not add any hint about the original problem, the user, or software. Do not summarise or reword the abstract.
3. Save the reply as `2_domains.md`.

## Pick the domain

Show the user the list. Recommend the most unexpected candidate with fit of 6 or more, and go with it unless they pick another. They can also name a field that is not on the list.

## Stage 3: Deep dive (fresh subagent)

1. Render `prompts/3_deep_dive.md` with `{domain}`, `{phenomenon}` (from the list entry) and `{abstract}`. Save it as `domains/<domain-slug>/3_deep_dive.prompt.md`.
2. Launch a **new** `general-purpose` Agent (never reuse the stage 2 one) with the same preamble as stage 2, except the last sentence: "Return the full explanation as markdown." Add nothing else.
3. Save the reply as `domains/<domain-slug>/3_deep_dive.md`. If it drifted into talking about computers or applications, launch a fresh agent again rather than editing it.

## Stage 4: Map back (you do this)

Render `prompts/4_map_back.md` with `{problem}`, `{abstract}`, `{domain}` and `{deep_dive}`, and answer it yourself, in full, in this conversation. Translate faithfully before judging. Keep the awkward parts awkward: do not quietly convert them back into the conventional fix. Save as `domains/<domain-slug>/4_map_back.md`.

## Stage 5: Assumption violations (you do this)

Answer `prompts/5_assumptions.md` as a follow-up to stage 4. Save as `domains/<domain-slug>/5_assumptions.md`.

## Wrap up

1. Concatenate the stages into `domains/<domain-slug>/REPORT.md` with headings: the problem without computing terms, candidate domains, how the field handles it, mapped back onto the software, assumptions it breaks.
2. Tell the user, in a few sentences, the single most promising idea and the first experiment, and point them to the report.
3. Offer to repeat stages 3 to 5 with another domain from the same list. Reuse `1_abstract.md` and `2_domains.md`; each domain gets its own folder.

## Rules that protect the isolation

- Never paste the problem, its component names, or your own summary of it into a stage 2 or 3 agent prompt.
- Never let a stage 2 or 3 agent read the repo: `runs/` contains `problem.md`.
- Never use a `fork` subagent for stages 2 or 3: a fork inherits this conversation, which defeats the point.
- If the user edits the abstract, rerun stage 2 from scratch.
