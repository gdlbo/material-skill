# Slint

One job: Material 3 in Slint apps via material-slint, and where Slint questions belong.

- Component library: [material-slint](https://github.com/gdlbo/material-slint) — import components from `@material` (barrel `ui/index.slint`); theme via `M3Theme`, motion via `M3Motion`, adaptive width classes via `M3Adaptive`. Per-component Slint names are in each component file's platform mapping; if a component is absent there, say so instead of inventing a name.
- Slint language/API questions (properties, layouts, callbacks, editions, backends) go to the official Slint documentation: https://docs.slint.dev — not to this skill and not to memory. Version facts: [version snapshot](version-snapshot.md).
- Density: touch mode on Android (48dp targets), desktop density otherwise; hover actions need touch/keyboard equivalents. See [accessibility](accessibility.md).
- Layout by window width class (`M3Adaptive`), same navigation adaptation as other platforms; see [adaptive layouts](adaptive-layouts.md).
- Labels are properties with English defaults in the library; app strings are localized by the app, not hardcoded in library components.
- Verify by building the affected target and observing the gallery/app at relevant sizes; compilation alone is not visual proof. See [verification](verification.md).

Stop: inventing a material-slint component or property that is not in its public API.
