# Layout and spacing

One job: arrange regions so hierarchy is obvious before any container is added.

- [SHOULD: official] Decision order: user goal → platform conventions → information architecture/navigation → component semantics → theme/adaptive behavior → brand → decoration. Never start from decoration.
- One dominant action per region; secondary actions step down in emphasis. Progressive disclosure over showing everything at once.
- Spacing on a 4dp/8dp rhythm [DEFAULT: overridable]; compact window margin 16dp, wider windows get larger margins and a max content width instead of stretching text lines.
- Group with alignment, spacing, and typography first. Containers are the last grouping tool; see the containment budget in [shape and containment](shape-and-containment.md).
- Layout must survive resize, rotation, IME opening, font scaling to 200%, and long localized labels without overlap or lost actions. State (scroll, selection, drafts) survives resize and navigation.
- Scrollers: one primary scroll direction per region; nested same-direction scrollers need a deliberate reason. Keep the primary action reachable while scrolling (app bar, FAB, or sticky action row — pick one).
- Canonical layouts: list-detail, supporting pane, and feed/grid are the default answers for expanded windows; see [adaptive layouts](adaptive-layouts.md).

Stop: if hierarchy needs a paragraph to explain, fix layout before adding color or containers.
