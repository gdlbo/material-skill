# Checkbox

Read this file when the task names or implies this component. Decision rules first, platform mapping last. Token values live in [style tokens](../style-tokens.md); this file names roles only.

## When to use

Selecting any number of independent options, or a parent with partial selection.

## When not to use

Not for mutually exclusive choices (radio) and not for instant on/off settings (switch).

## Variants

Standard; indeterminate parent state.

## Anatomy

Box, checkmark/dash, label (row).

## States

[SHOULD: official] Cover every reachable state, not only the resting one: Unchecked, checked, indeterminate, hovered, focused, pressed, disabled, error.

## Token roles

Checked: primary/on-primary; unchecked outline: on-surface-variant. Use semantic foreground/background pairs; do not hardcode colors. See [color](../color.md) and [style tokens](../style-tokens.md).

## Accessibility

[MUST: platform/a11y] Label is part of the target; state announced; group label for related checkboxes. Touch targets are 48dp on Android; visible focus and keyboard operation are required on desktop/web. See [accessibility](../accessibility.md).

## Platform mapping

Verify the exact symbol and opt-in on the resolved library version before writing code; a stable artifact can contain experimental symbols. See [version snapshot](../version-snapshot.md).

- **Compose (Android):** Checkbox, TriStateCheckbox; rows via ListItem or custom row with toggleable.
- **Web:** md-checkbox. Material Web (`@material/web`) is in maintenance mode; check [web](../web.md) before choosing it for new work.
- **Slint:** M3Checkbox, M3CheckboxTile. Import from `@material` (material-slint); Slint language questions go to the official Slint docs, not this skill. See [slint](../slint.md).

## Do / don't

- Do: Whole row toggles; keep label short with supporting text if needed.
- Don't: Do not apply changes instantly without making that obvious; checkboxes usually apply on submit.

## Checklist

- [ ] Variant chosen by interaction, not silhouette
- [ ] All reachable states implemented or explicitly out of scope
- [ ] Token roles only, no hardcoded colors/sizes copied from defaults
- [ ] Accessible name, state, focus, and target size verified
- [ ] Long localized labels, font scaling/zoom, dark and dynamic color checked
- [ ] Platform symbol and opt-in verified on the resolved version

## Stop conditions

Stop if toggling takes immediate effect like a setting — use a switch.

## Sources

- Material 3 component guidance: https://m3.material.io/components/checkbox/overview
- Source catalog and freshness rules: [sources](../sources.md)
