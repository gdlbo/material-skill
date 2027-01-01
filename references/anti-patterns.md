# Anti-patterns

Final review pass. Each item is a defect unless a stated product reason overrides it.

- Nested cards, cards for every list row, container + outline + shadow + fill on one boundary. See [shape and containment](shape-and-containment.md).
- Every action filled/primary; primary action indistinguishable from secondary.
- Hardcoded colors, sizes, or copied component defaults instead of theme roles/tokens.
- Placeholder as label; error shown only by red color; input cleared on error.
- Spinner for known-duration work; fake progress; content hidden during refresh; empty/error states undesigned.
- Menu for destinations, tabs for app navigation, dialog for long tasks, snackbar for blocking errors, tooltip for essential text.
- Bottom app bar + navigation bar together; destinations changing per screen; FAB for minor actions.
- Glass/glow/blur/gradient decoration presented as Material; expressive devices on every element.
- Hover-only actions with no touch/keyboard equivalent; focus invisible; targets under 48dp on touch.
- Version claims from memory; alpha APIs in production without isolation and fallback. See [version snapshot](version-snapshot.md).
