# Segmented buttons

Read this file when the task names or implies this component. Decision rules first, platform mapping last. Token values live in [style tokens](../style-tokens.md); this file names roles only.

## When to use

Choosing one (or a few) from 2–5 short, related options, e.g. view mode or filter scope.

## When not to use

Not for navigation between destinations (tabs) and not for long labels or >5 options.

## Variants

Single-select, multi-select; with icons and/or labels.

## Anatomy

Connected container segments, checkmark on selected, label/icon.

## States

[SHOULD: official] Cover every reachable state, not only the resting one: Selected, unselected, hovered, focused, pressed, disabled per segment.

## Token roles

Selected: secondary-container/on-secondary-container; outline border. Use semantic foreground/background pairs; do not hardcode colors. See [color](../color.md) and [style tokens](../style-tokens.md).

## Accessibility

[MUST: platform/a11y] Expose as a radio group (single) or checkboxes (multi); arrow-key navigation on desktop/web. Touch targets are 48dp on Android; visible focus and keyboard operation are required on desktop/web. See [accessibility](../accessibility.md).

## Platform mapping

Verify the exact symbol and opt-in on the resolved library version before writing code; a stable artifact can contain experimental symbols. See [version snapshot](../version-snapshot.md).

- **Compose (Android):** SingleChoiceSegmentedButtonRow / MultiChoiceSegmentedButtonRow with SegmentedButton.
- **Web:** No stable @material/web segmented button; token-build or framework equivalent. Material Web (`@material/web`) is in maintenance mode; check [web](../web.md) before choosing it for new work.
- **Slint:** M3Segmented. Import from `@material` (material-slint); Slint language questions go to the official Slint docs, not this skill. See [slint](../slint.md).

## Do / don't

- Do: Keep labels to one or two words and equal widths.
- Don't: Do not use for form fields with validation; use radio/chips.

## Checklist

- [ ] Variant chosen by interaction, not silhouette
- [ ] All reachable states implemented or explicitly out of scope
- [ ] Token roles only, no hardcoded colors/sizes copied from defaults
- [ ] Accessible name, state, focus, and target size verified
- [ ] Long localized labels, font scaling/zoom, dark and dynamic color checked
- [ ] Platform symbol and opt-in verified on the resolved version

## Stop conditions

Stop if options need descriptions — use a radio group/list.

## Sources

- Material 3 component guidance: https://m3.material.io/components/segmented-button/overview
- Source catalog and freshness rules: [sources](../sources.md)
