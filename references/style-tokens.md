# Material 3 Style Tokens

Use this reference when choosing or reviewing tokens, not as a table of values to paste into each component. Start with the [official styles and component sources](sources.md#material-3-specification) and the installed library's public defaults.

## Color and surface roles

| Intent | Prefer | Avoid |
| --- | --- | --- |
| App canvas and nested emphasis | `surface` and appropriate `surfaceContainer*` roles; `onSurface` for default content and `onSurfaceVariant` for secondary content | Reducing opacity on the whole container or treating `surfaceContainerHighest` as a required wrapper |
| Main action and emphasized content | Component-default `primary` / `onPrimary`, or `primaryContainer` / `onPrimaryContainer` for a lower-emphasis container | White text hardcoded on a seed color, or arbitrary swaps across role pairs |
| Secondary accent and selection | Start with the component's selected roles; use secondary or tertiary pairs for an intentional accent | Using tertiary as a universal selected/success color, or hue as the only selected cue |
| Required boundary, quiet separation | `outline` for meaningful boundaries when the component calls for one; `outlineVariant` for low-emphasis separation | Giving an unfocused outline, focus ring, and validation error the same treatment; removing a required boundary for minimalism |
| Error and inverse surfaces | `error` / `onError`, `errorContainer` / `onErrorContainer`, and `inverseSurface` / `inverseOnSurface` where the component uses them | Using error as a decorative accent or assuming inverse is just black in light theme |

Keep complete light and dark schemes; test dynamic color separately rather than assuming a custom foreground matches it. For app-specific success or warning roles, define pairs centrally and pair the color with text or iconography. Check state-layer composition over the actual background (especially selected + focused), not just the underlying swatch. Use the component's ripple, state layer and focus treatment before inventing an opacity or stacking two effects.

## Shape, type and spacing

- Compose Material 3 `1.5.0` baseline corner scale includes none `0dp`, extra small `4dp`, small `8dp`, medium `12dp`, large `16dp`, extra large `28dp`, and full (relative to dimensions). The source also contains increased large `20dp`, increased extra large `32dp`, and extra-extra large `48dp`. These are versioned reference values, **not** overrides for themed components or a web conversion table. Prefer public `MaterialTheme.shapes` and component defaults.
- Use a full shape for a component family that calls for it, not as a default for cards, fields and sheets. For connected controls, keep adjoining corners visually compatible; use start/end rather than left/right so direction follows locale. Clip ripple/content to the intended shape without shrinking the hit target or clipping focus.
- Treat a shape change as feedback for an actual press, selection, or expansion. Distinguish large display/editorial shapes from routinely repeated item shapes. Provide the same state information without motion.
- Choose Material type roles by job: display/headline for hierarchy, title for identity, body for reading, and label for controls. Use the emphasized variant only where available and justified; don't simulate it by making every label bold. Let long labels grow or wrap where the component allows.
- Use the existing layout rhythm (often an 8dp grid with 4dp half-steps); component padding, insets, text metrics, and hit targets take precedence. Do not quantize them just to fit a grid.

## Depth and state

- Tonal elevation and shadow are separate: use semantic surface levels or the component's tonal behavior for hierarchy; use shadow for actual overlap or the component's specified state. A high-emphasis container does not automatically need a shadow.
- Compose Material 3 `1.5.0` elevation levels L0–L5 map to `0`, `1`, `3`, `6`, `8`, `12dp`. These are not CSS shadow recipes. For example, the filled card's dragged elevation is L3, not the elevated card's L4; let `CardDefaults` select the variant/state value in code.
- Preserve default focus indicators and default outlined component borders when they carry an interaction cue. Do not apply an extra focus ring over a library ring or replace it with a subtle hover-style tint. Test clipping, overlap, and contrast in the actual layout.
