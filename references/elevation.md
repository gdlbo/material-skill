# Elevation and depth

One job: depth via tone first, shadow last.

- [SHOULD: official] Tonal elevation: higher surface-container roles read as closer. Shadows are reserved for components that float over content (FAB, menus, dialogs, dragged items) and come from the component defaults.
- Do not copy internal shadow/elevation defaults into app code; override only with a product or accessibility reason.
- Scrolled app bars and sticky regions signal depth by surface-container fill, not by adding a shadow line. See [top app bar](components/top-app-bar.md).
- Depth budget follows the containment budget: at most 2 levels from region surface to content. See [shape and containment](shape-and-containment.md).

Stop: decorative shadows on static content are removed, not tuned.
