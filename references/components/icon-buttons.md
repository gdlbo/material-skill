# Icon buttons

Read this file when the task names or implies this component. Decision rules first, platform mapping last. Token values live in [style tokens](../style-tokens.md); this file names roles only.

## When to use

Compact icon-only actions in app bars, toolbars, and list rows.

## When not to use

Not for primary actions that need a label, and not with unfamiliar icons.

## Variants

Standard, filled, filled-tonal, outlined; toggle variants; Expressive widths (narrow/default/wide).

## Anatomy

Container (optional), icon.

## States

[SHOULD: official] Cover every reachable state, not only the resting one: Enabled, hovered, focused, pressed, disabled, selected (toggle).

## Token roles

Standard: on-surface-variant; filled: primary/on-primary; tonal: secondary-container. Use semantic foreground/background pairs; do not hardcode colors. See [color](../color.md) and [style tokens](../style-tokens.md).

## Accessibility

[MUST: platform/a11y] Every icon button has a content description; toggle exposes selected state; 48dp target even if the visual is 40dp. Touch targets are 48dp on Android; visible focus and keyboard operation are required on desktop/web. See [accessibility](../accessibility.md).

## Platform mapping

Verify the exact symbol and opt-in on the resolved library version before writing code; a stable artifact can contain experimental symbols. See [version snapshot](../version-snapshot.md).

- **Compose (Android):** IconButton, FilledIconButton, FilledTonalIconButton, OutlinedIconButton, toggle variants.
- **Web:** md-icon-button, md-filled-icon-button, md-filled-tonal-icon-button, md-outlined-icon-button. Material Web (`@material/web`) is in maintenance mode; check [web](../web.md) before choosing it for new work.
- **Slint:** M3IconButton, M3IconToggleButton (IconButtonVariant/IconButtonWidth). Import from `@material` (material-slint); Slint language questions go to the official Slint docs, not this skill. See [slint](../slint.md).

## Do / don't

- Do: Use familiar Material Symbols and keep meaning stable across screens.
- Don't: Do not rely on tooltip-only discovery for critical actions.

## Checklist

- [ ] Variant chosen by interaction, not silhouette
- [ ] All reachable states implemented or explicitly out of scope
- [ ] Token roles only, no hardcoded colors/sizes copied from defaults
- [ ] Accessible name, state, focus, and target size verified
- [ ] Long localized labels, font scaling/zoom, dark and dynamic color checked
- [ ] Platform symbol and opt-in verified on the resolved version

## Stop conditions

Stop if the icon needs a paragraph to explain — use a labeled button.

## Sources

- Material 3 component guidance: https://m3.material.io/components/icon-buttons/overview
- Source catalog and freshness rules: [sources](../sources.md)
