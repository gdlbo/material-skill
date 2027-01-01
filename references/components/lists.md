# Lists

Read this file when the task names or implies this component. Decision rules first, platform mapping last. Token values live in [style tokens](../style-tokens.md); this file names roles only.

## When to use

Vertically scrolling rows of similar items: settings, messages, files, options.

## When not to use

Not for heterogeneous dashboard content (cards/grid) and not as a form layout hack.

## Variants

One-, two-, three-line; Expressive segmented/list-item shapes; selectable lists.

## Anatomy

Leading icon/avatar/checkbox, headline, supporting text, trailing meta/action.

## States

[SHOULD: official] Cover every reachable state, not only the resting one: Resting, hovered, focused, pressed, selected, disabled, swipe actions where supported.

## Token roles

surface / on-surface; selected: secondary-container; supporting on-surface-variant. Use semantic foreground/background pairs; do not hardcode colors. See [color](../color.md) and [style tokens](../style-tokens.md).

## Accessibility

[MUST: platform/a11y] Rows are one focus target when they act as one; trailing actions separately labeled; list semantics with position. Touch targets are 48dp on Android; visible focus and keyboard operation are required on desktop/web. See [accessibility](../accessibility.md).

## Platform mapping

Verify the exact symbol and opt-in on the resolved library version before writing code; a stable artifact can contain experimental symbols. See [version snapshot](../version-snapshot.md).

- **Compose (Android):** ListItem, LazyColumn/LazyRow; SegmentedListItem (Expressive, verify opt-in).
- **Web:** md-list, md-list-item. Material Web (`@material/web`) is in maintenance mode; check [web](../web.md) before choosing it for new work.
- **Slint:** M3ListItem. Import from `@material` (material-slint); Slint language questions go to the official Slint docs, not this skill. See [slint](../slint.md).

## Do / don't

- Do: Keep headline scannable; meta (time, count) trailing and quiet.
- Don't: Do not put buttons inside a clickable row without separate targets.

## Checklist

- [ ] Variant chosen by interaction, not silhouette
- [ ] All reachable states implemented or explicitly out of scope
- [ ] Token roles only, no hardcoded colors/sizes copied from defaults
- [ ] Accessible name, state, focus, and target size verified
- [ ] Long localized labels, font scaling/zoom, dark and dynamic color checked
- [ ] Platform symbol and opt-in verified on the resolved version

## Stop conditions

Stop if rows need rich media comparison — cards/carousel/grid.

## Sources

- Material 3 component guidance: https://m3.material.io/components/lists/overview
- Source catalog and freshness rules: [sources](../sources.md)
