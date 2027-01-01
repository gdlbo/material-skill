# Buttons

Read this file when the task names or implies this component. Decision rules first, platform mapping last. Token values live in [style tokens](../style-tokens.md); this file names roles only.

## When to use

One clear action: submit, confirm, save, navigate forward.

## When not to use

Not for destination switching (tabs/navigation), not for toggles (switch/segmented), not as links in prose.

## Variants

Elevated, filled, filled-tonal, outlined, text; Expressive sizes XS–XL and round/square shapes; toggle buttons in groups.

## Anatomy

Container, optional leading icon, label; icon-only belongs to icon buttons.

## States

[SHOULD: official] Cover every reachable state, not only the resting one: Enabled, hovered, focused, pressed, disabled; toggle adds selected.

## Token roles

Filled: primary/on-primary; tonal: secondary-container/on-secondary-container; outlined: outline + primary label; text: primary label. Use semantic foreground/background pairs; do not hardcode colors. See [color](../color.md) and [style tokens](../style-tokens.md).

## Accessibility

[MUST: platform/a11y] Label is a verb; 48dp target; disabled is not the only explanation of why an action is unavailable. Touch targets are 48dp on Android; visible focus and keyboard operation are required on desktop/web. See [accessibility](../accessibility.md).

## Platform mapping

Verify the exact symbol and opt-in on the resolved library version before writing code; a stable artifact can contain experimental symbols. See [version snapshot](../version-snapshot.md).

- **Compose (Android):** Button, ElevatedButton, FilledTonalButton, OutlinedButton, TextButton; ButtonGroup for connected actions.
- **Web:** md-filled-button, md-outlined-button, md-text-button, md-elevated-button, md-filled-tonal-button. Material Web (`@material/web`) is in maintenance mode; check [web](../web.md) before choosing it for new work.
- **Slint:** M3Button (ButtonVariant/ButtonShape/ButtonSize), M3ToggleButton, M3ButtonGroup. Import from `@material` (material-slint); Slint language questions go to the official Slint docs, not this skill. See [slint](../slint.md).

## Do / don't

- Do: One filled button per region; others step down in emphasis.
- Don't: Do not make every action filled, and do not disable the primary action without inline guidance.

## Checklist

- [ ] Variant chosen by interaction, not silhouette
- [ ] All reachable states implemented or explicitly out of scope
- [ ] Token roles only, no hardcoded colors/sizes copied from defaults
- [ ] Accessible name, state, focus, and target size verified
- [ ] Long localized labels, font scaling/zoom, dark and dynamic color checked
- [ ] Platform symbol and opt-in verified on the resolved version

## Stop conditions

Stop if two actions both claim to be primary — resolve hierarchy first.

## Sources

- Material 3 component guidance: https://m3.material.io/components/buttons/overview
- Source catalog and freshness rules: [sources](../sources.md)
