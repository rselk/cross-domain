I want a rigorous, technical understanding of how a specific field handles a specific dynamic.

## The field

Mass-claims civil procedure (US multidistrict litigation and bellwether trials, German KapMuG model proceedings, English Group Litigation Orders)

Specifically: One event makes thousands of separate claimants bring the same question to many courts at once, and each case would need an expensive, slow ruling from scarce judicial capacity.

## The dynamic it must handle

<dynamic>
**The system:** Forty identical, independent gatherers each answer a steady stream of arrivals, about twenty-five thousand per second in total at the busiest times, and every arrival needs one of a few thousand distinct items. There are two places to get an item. A near shelf hands over a ready copy almost instantly (about two units of time). A single deep source can make a fresh copy, but each fresh copy takes about sixty times longer (around one hundred and twenty units) and occupies part of the source's limited working capacity while it is made. Copies on the near shelf are thrown away a fixed five minutes after they are placed there. A small number of items are wanted far more often than the rest.

**The tension:** When a heavily wanted copy disappears from the shelf, every gatherer who needs it in the next instant finds the shelf empty at the same moment. None of them knows the others are also empty-handed, so hundreds go to the deep source at once and ask it to make the same item. The deep source's capacity is overwhelmed, the time to answer anything stretches from about forty units to about three thousand, and arrivals that wait too long give up and immediately arrive again, adding to the pile. The system takes thirty to ninety seconds to settle. The worst episodes follow a deliberate change to one attribute of many popular items: all of their shelf copies are removed together, so many simultaneous rushes start at once, several times a day.

**What has been tried and why it fails:** (1) Making each shelf copy's lifetime a little random so they do not all vanish together. This spreads out ordinary expiry, but does nothing when many copies are removed deliberately at the same instant. (2) A single shared token per item that a gatherer must hold before asking the deep source; only the holder may ask. The place that hands out tokens becomes its own crowded chokepoint and adds a delay to every empty-shelf event, even calm ones. (3) Each gatherer remembers that it has already asked for an item and makes its own later arrivals wait for that answer. This helps inside one gatherer but not across forty, who still do not know about each other.

**Constraints:** One attribute of each item (its price) must be correct within ten seconds of being changed at the source; everything else about a copy may be a few seconds out of date. The deep source's capacity cannot be increased for now. The forty gatherers are interchangeable and keep nothing of their own between arrivals; any of them may get any arrival.

**What "solved" would look like:** After a bulk change to popular items, answer times stay close to their normal forty units, the deep source's load rises by a small, bounded amount instead of spiking, no item is made more than a handful of times at once, and changed prices are visible everywhere within ten seconds.
</dynamic>

## What I need

Explain, at the level of a specialist's textbook or review article, exactly how this field solves this. I do not want a high-level summary and I do not want metaphors. I want the actual machinery.

1. **Mechanisms.** The specific physical, chemical, biological, procedural or social mechanisms involved, step by step. Name the components and what each one does.
2. **Quantities and equations.** The governing equations, rate laws, thresholds, constants and typical magnitudes. Show how the key variables relate. If the field uses a model (differential equations, kinetics, a stochastic process, a rule system), write it out.
3. **Feedback loops.** Every feedback loop: what is sensed, by what, with what delay, and what it changes. Say which loops are positive and which are negative, and how they are kept from running away or oscillating.
4. **Trade-offs.** What the solution costs. What it gives up to work. What the field accepts as imperfect or wasteful, and why that is the better deal.
5. **Failure modes and edge cases.** When the mechanism breaks, what that looks like, and what the field does about it (backup mechanisms, recovery, or simply accepting the loss).
6. **The non-obvious part.** What a newcomer to this field is usually surprised by: the counter-intuitive design choice, the thing that looks like a flaw but is load-bearing.

## Rules

- Do not guess or mention where the description of the dynamic came from.
- Stay entirely inside the field. Do not compare it to computers, software, networks, businesses or anything outside the field. Do not speculate about applications elsewhere. Do not mention that this might be useful for something else.
- Be precise. Where something is uncertain or contested in the field, say so rather than smoothing it over.
- Depth over breadth. It is better to explain two mechanisms completely than six superficially.
