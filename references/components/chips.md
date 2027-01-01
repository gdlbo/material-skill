# Chips

Read this file when the task names or implies this component. Decision rules first, platform mapping last. Token values live in [style tokens](../style-tokens.md); this file names roles only.

## When to use

Compact choices, filters, inputs, and suggestions in a flowing row.

## When not to use

Not for primary actions (buttons) and not as navigation.

## Variants

Assist, filter (selectable), input (removable), suggestion.

## Anatomy

Container, optional leading icon/avatar, label, optional trailing remove icon.

## States

[SHOULD: official] Cover every reachable state, not only the resting one: Unselected, selected (filter), hovered, focused, pressed, disabled.

## Token roles

Selected filter: secondary-container/on-secondary-container; outline otherwise. Use semantic foreground/background pairs; do not hardcode colors. See [color](../color.md) and [style tokens](../style-tokens.md).

## Accessibility

[MUST: platform/a11y] Filter chips expose selected state; input chip remove action labeled with the value; row wraps or scrolls predictably. Touch targets are 48dp on Android; visible focus and keyboard operation are required on desktop/web. See [accessibility](../accessibility.md).

## Platform mapping

Verify the exact symbol and opt-in on the resolved library version before writing code; a stable artifact can contain experimental symbols. See [version snapshot](../version-snapshot.md).

- **Compose (Android):** AssistChip, FilterChip, InputChip, SuggestionChip.
- **Web:** md-assist-chip, md-filter-chip, md-input-chip, md-suggestion-chip. Material Web (`@material/web`) is in maintenance mode; check [web](../web.md) before choosing it for new work.
- **Slint:** M3AssistChip, M3FilterChip, M3ToggleChip, M3SuggestionChip, M3InputChip. Import from `@material` (material-slint); Slint language questions go to the official Slint docs, not this skill. See [slint](../slint.md).

## Do / don't

- Do: Use filter chips for a visible, scannable filter set.
- Don't: Do not put long sentences or critical actions in chips.

## Checklist

- [ ] Variant chosen by interaction, not silhouette
- [ ] All reachable states implemented or explicitly out of scope
- [ ] Token roles only, no hardcoded colors/sizes copied from defaults
- [ ] Accessible name, state, focus, and target size verified
- [ ] Long localized labels, font scaling/zoom, dark and dynamic color checked
- [ ] Platform symbol and opt-in verified on the resolved version

## Stop conditions

Stop if there are dozens of options — use a menu/search instead.

## Sources

- Material 3 component guidance: https://m3.material.io/components/chips/overview
- Source catalog and freshness rules: [sources](../sources.md)
