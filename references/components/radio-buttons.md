# Radio buttons

Read this file when the task names or implies this component. Decision rules first, platform mapping last. Token values live in [style tokens](../style-tokens.md); this file names roles only.

## When to use

Choosing exactly one from a small visible set of options.

## When not to use

Not for instant-effect settings with two states (switch) and not for long lists (menu/search).

## Variants

Standard; radio tiles/rows with supporting text.

## Anatomy

Circle with dot when selected, label row.

## States

[SHOULD: official] Cover every reachable state, not only the resting one: Selected, unselected, hovered, focused, pressed, disabled, error (group).

## Token roles

Selected: primary; unselected outline on-surface-variant. Use semantic foreground/background pairs; do not hardcode colors. See [color](../color.md) and [style tokens](../style-tokens.md).

## Accessibility

[MUST: platform/a11y] Group has a label; arrow keys move selection; error describes the group, not one option. Touch targets are 48dp on Android; visible focus and keyboard operation are required on desktop/web. See [accessibility](../accessibility.md).

## Platform mapping

Verify the exact symbol and opt-in on the resolved library version before writing code; a stable artifact can contain experimental symbols. See [version snapshot](../version-snapshot.md).

- **Compose (Android):** RadioButton with selectableGroup / ListItem rows.
- **Web:** md-radio. Material Web (`@material/web`) is in maintenance mode; check [web](../web.md) before choosing it for new work.
- **Slint:** M3RadioButton, M3RadioGroup, M3RadioTile, M3RadioSheet for sheet presentation. Import from `@material` (material-slint); Slint language questions go to the official Slint docs, not this skill. See [slint](../slint.md).

## Do / don't

- Do: Show all options when there are few; preselect the safe default.
- Don't: Do not use radio for optional multi-choice.

## Checklist

- [ ] Variant chosen by interaction, not silhouette
- [ ] All reachable states implemented or explicitly out of scope
- [ ] Token roles only, no hardcoded colors/sizes copied from defaults
- [ ] Accessible name, state, focus, and target size verified
- [ ] Long localized labels, font scaling/zoom, dark and dynamic color checked
- [ ] Platform symbol and opt-in verified on the resolved version

## Stop conditions

Stop if options need search or exceed ~7 — menu/search.

## Sources

- Material 3 component guidance: https://m3.material.io/components/radio-button/overview
- Source catalog and freshness rules: [sources](../sources.md)
