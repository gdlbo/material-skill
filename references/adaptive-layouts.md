# Adaptive layouts

One job: layout by window size class, not device name.

- [SHOULD: official] Width classes: compact <600dp, medium 600–839dp, expanded 840–1199dp, large 1200–1599dp, extra-large ≥1600dp (Android dp; web uses equivalent CSS breakpoints — do not paste dp values into CSS without converting intent). Height classes matter for landscape phones and split screen.
- Navigation adapts: navigation bar (compact) → rail (medium) → rail/drawer (expanded+). Same destinations, same state. See [navigation bar](components/navigation-bar.md), [navigation rail](components/navigation-rail.md), [navigation drawer](components/navigation-drawer.md).
- Canonical layouts: list-detail for browsing subjects, supporting pane for detail+context, feed for card streams. Panes collapse predictably to one column with back navigation.
- Foldables and multi-window: hinge/posture and resizability are inputs, not edge cases; content avoids the hinge, state survives resize.
- Touch and pointer coexist: hover actions have touch equivalents, targets stay ≥48dp on touch, keyboard focus order follows visual order. See [accessibility](accessibility.md).
- Max content width on large windows; extra space becomes margins/panes, not stretched lines. See [layout](layout.md).

Stop: a layout keyed to a device model name instead of window size is rewritten.
