# Web

One job: Material on the web, honestly about library status. Versions: [version snapshot](version-snapshot.md).

- `@material/web` (Material Web Components) is in maintenance mode pending new maintainers; its own README recommends Angular Material instead. Choosing it for new work is a deliberate, recorded decision. Many M3 components have no @material/web equivalent — component files say so per component.
- Framework libraries (Angular Material, MUI, Vuetify, etc.) implement Material with their own component sets and token systems; follow the chosen framework's docs and verify component availability there. See [web frameworks](web-frameworks.md).
- Tokens: CSS custom properties from the theme; semantic pairs as in [color](color.md). Do not paste Android dp values into CSS; convert intent to CSS breakpoints/spacing. See [adaptive layouts](adaptive-layouts.md).
- Web platform rules win where they conflict with Android habits: focus visible, keyboard patterns per ARIA practices, zoom to 200%, reduced motion media query, form semantics and autofill.
- Expressive parity is not automatic on web; verify per component and library.

Stop: assuming an Android Expressive component exists on web because it exists in Compose.
