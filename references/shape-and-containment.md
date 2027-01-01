# Shape and containment

One job: corner shape, borders, and how many containers a region may nest.

## Containment budget

[HEURISTIC: skill] At most 1 nested explicit container per 3 meaningful content units, max 2 nesting levels from region surface to content, no cards inside cards. Count containers per region in the report; exceeding the budget needs a stated reason. This is a review heuristic, not a Material requirement.

- Shape scale (extra-small … extra-large, full) is applied by component role from the theme; Expressive shape morphing is for state feedback (press, selection), not decoration. See [expressive](expressive.md).
- Each stroke has one job: outline for required interactive boundaries, outline-variant for low-emphasis dividers. Do not combine outline + shadow + fill to separate the same boundary; pick one. See [elevation](elevation.md) and [divider](components/divider.md).
- Containment answers "these belong together and act together". If elements do not act together, spacing and headings group them instead; see [layout](layout.md).

Stop: a container whose removal changes nothing must be removed.
