# Material 3 Expressive

One job: where expression helps hierarchy or feedback, and how much is enough.

## Gate

[SHOULD: official] Expressive is for primary moments and state changes: hero actions, selection, loading, onboarding, empty states. Routine workflows (settings, forms, dense lists) stay calm. If everything is expressive, nothing is.

## Intensity budget

[HEURISTIC: skill] Per region, pick at most one expressive device (shape morph, emphasized type, saturated color, springy motion) for the primary element; supporting elements use standard styling. State the budget in the report.

## What changes vs standard M3

- Components: button groups, split button, FAB menu, loading indicator, toolbar, short navigation bar, wavy progress — see each file in [components](component-specs.md).
- Shape: larger radii and shape morphing on press/selection. Type: emphasized weights for hierarchy. Color: more saturated container roles for primary moments. Motion: spring-based spatial scheme; see [motion](motion.md).
- Availability is per symbol and per platform: a stable artifact can contain experimental Expressive symbols (e.g. Compose Material3 1.5.0 stable, LoadingIndicator still experimental opt-in). Verify on the resolved version; see [version snapshot](version-snapshot.md). Expressive does not inherently require alpha, and web/Slint parity is not automatic.

Stop: expression that moves targets, hides labels, or breaks reduced-motion meaning is removed.
