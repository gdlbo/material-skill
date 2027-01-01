# Web frameworks

One job: picking the Material implementation per framework. Current versions: [version snapshot](version-snapshot.md).

| Stack | Default Material option | Notes |
|---|---|---|
| Angular | Angular Material | Recommended by the Material Web team over @material/web |
| React | MUI (Material UI) | Own token/theme system; verify M3 vs M2 styling per version |
| Vue | Vuetify | Material-based; verify component coverage |
| Svelte / plain / other | @material/web web components or token-built components | Maintenance-mode caveat; see [web](web.md) |

- Verify: component coverage for the needed set, theming/token model, accessibility implementation (focus, keyboard, ARIA), bundle/update cadence, and license — on the framework's current docs, not memory.
- One Material implementation per app; mixing two component libraries breaks tokens, focus, and density consistency.
- Custom components built from tokens follow the same component files in this skill; the framework is an implementation detail.

Stop: adding a second Material library to get one missing component.
