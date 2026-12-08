Below is a description of a dynamic: a system with flows, constraints and a recurring failure. It is deliberately described without naming any particular field.

<dynamic>
**The system:** Forty identical, independent gatherers each answer a steady stream of arrivals, about twenty-five thousand per second in total at the busiest times, and every arrival needs one of a few thousand distinct items. There are two places to get an item. A near shelf hands over a ready copy almost instantly (about two units of time). A single deep source can make a fresh copy, but each fresh copy takes about sixty times longer (around one hundred and twenty units) and occupies part of the source's limited working capacity while it is made. Copies on the near shelf are thrown away a fixed five minutes after they are placed there. A small number of items are wanted far more often than the rest.

**The tension:** When a heavily wanted copy disappears from the shelf, every gatherer who needs it in the next instant finds the shelf empty at the same moment. None of them knows the others are also empty-handed, so hundreds go to the deep source at once and ask it to make the same item. The deep source's capacity is overwhelmed, the time to answer anything stretches from about forty units to about three thousand, and arrivals that wait too long give up and immediately arrive again, adding to the pile. The system takes thirty to ninety seconds to settle. The worst episodes follow a deliberate change to one attribute of many popular items: all of their shelf copies are removed together, so many simultaneous rushes start at once, several times a day.

**What has been tried and why it fails:** (1) Making each shelf copy's lifetime a little random so they do not all vanish together. This spreads out ordinary expiry, but does nothing when many copies are removed deliberately at the same instant. (2) A single shared token per item that a gatherer must hold before asking the deep source; only the holder may ask. The place that hands out tokens becomes its own crowded chokepoint and adds a delay to every empty-shelf event, even calm ones. (3) Each gatherer remembers that it has already asked for an item and makes its own later arrivals wait for that answer. This helps inside one gatherer but not across forty, who still do not know about each other.

**Constraints:** One attribute of each item (its price) must be correct within ten seconds of being changed at the source; everything else about a copy may be a few seconds out of date. The deep source's capacity cannot be increased for now. The forty gatherers are interchangeable and keep nothing of their own between arrivals; any of them may get any arrival.

**What "solved" would look like:** After a bulk change to popular items, answer times stay close to their normal forty units, the deep source's load rises by a small, bounded amount instead of spiking, no item is made more than a handful of times at once, and changed prices are visible everywhere within ten seconds.
</dynamic>

Identify fields of human or natural knowledge that have had to deal with this exact dynamic and have developed real, specific solutions to it.

## Rules

- Exclude entirely: computer science, software engineering, information technology, telecommunications network engineering, operations research as applied to business, management science, business management, economics of firms, and logistics/supply-chain management. Do not include anything an engineer at a technology company would already know.
- Look widely: biology at every scale (molecular, cellular, physiological, ecological, evolutionary), medicine, physics, chemistry, materials science, geology, hydrology, meteorology, oceanography, astronomy, agriculture, forestry, fisheries, mycology, animal behaviour, linguistics, music and performance, architecture and building physics, traditional crafts, law and legal procedure, religious and monastic practice, military history, sport, cooking and fermentation, textile production, mining, navigation, archaeology, and anything else.
- The match must be structural, not superficial. The field must face the same tension (same kind of contention, same kind of delayed feedback, same kind of decay) and must have a mechanism that actually handles it.
- Give at least 12 candidates.

## For each candidate, give

- `domain`: the field, specific enough to research (e.g. "ant colony foraging recruitment", not "biology").
- `phenomenon`: the concrete situation in that field where this dynamic appears.
- `mechanism_hint`: one sentence on how the field handles it.
- `fit`: 1-10, how precisely the dynamic matches.
- `unexpectedness`: 1-10, how surprising this field would be to an engineer reading the list (10 = nobody would ever have thought to look there).

Order the list from most to least unexpected.
