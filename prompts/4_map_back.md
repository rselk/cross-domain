I have a software engineering problem. Separately, I have studied how an unrelated field solves a structurally similar dynamic. I want you to map that field's mechanism onto my software system as literally as possible.

## My software problem

<problem>
{problem}
</problem>

## The same problem, described without computing terms

<dynamic>
{abstract}
</dynamic>

## How {domain} handles this dynamic

<foreign_mechanism>
{deep_dive}
</foreign_mechanism>

## What I need

1. **Literal correspondence table.** For every component, variable, rate, threshold and feedback loop in the foreign mechanism, name the exact counterpart in my system (a specific component, signal, data structure, timer, metric, or policy). Where there is no counterpart today, say "missing" and describe what would have to exist.
2. **The design.** Describe the architecture you get if you implement the foreign mechanism faithfully, including its equations, thresholds and feedback loops translated into concrete parameters for my system. Be specific enough that an engineer could start building it.
3. **The awkward parts.** List every place where the mapping feels wrong, strange, wasteful, or violates normal software practice. Do NOT smooth these over or "fix" them back into a conventional design. For each one, explain what the foreign field gets from that awkward property, and whether my system could get the same thing. The breakthrough is most likely hiding here.
4. **What does not transfer.** Parts of the mechanism that depend on something my system genuinely lacks, and whether there is a substitute.
5. **A first experiment.** The smallest change that would test whether the core idea works in my system, and what measurement would tell me.

Translate faithfully first and judge second. Resist the pull toward the standard industry answer to my problem; I already know it.
