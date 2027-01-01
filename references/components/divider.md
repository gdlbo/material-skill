# Divider

Read this file when the task names or implies this component. Decision rules first, platform mapping last. Token values live in [style tokens](../style-tokens.md); this file names roles only.

## When to use

Separating content groups when spacing alone is not enough.

## When not to use

Not as decoration between every row; not as a container border substitute.

## Variants

Full-width, inset (aligned to content), middle-inset; vertical variant.

## Anatomy

Line only.

## States

[SHOULD: official] Cover every reachable state, not only the resting one: Static.

## Token roles

outline-variant. Use semantic foreground/background pairs; do not hardcode colors. See [color](../color.md) and [style tokens](../style-tokens.md).

## Accessibility

[MUST: platform/a11y] Decorative for assistive tech; structure comes from headings/lists, not dividers. Touch targets are 48dp on Android; visible focus and keyboard operation are required on desktop/web. See [accessibility](../accessibility.md).

## Platform mapping

Verify the exact symbol and opt-in on the resolved library version before writing code; a stable artifact can contain experimental symbols. See [version snapshot](../version-snapshot.md).

- **Compose (Android):** HorizontalDivider, VerticalDivider.
- **Web:** md-divider. Material Web (`@material/web`) is in maintenance mode; check [web](../web.md) before choosing it for new work.
- **Slint:** M3Divider. Import from `@material` (material-slint); Slint language questions go to the official Slint docs, not this skill. See [slint](../slint.md).

## Do / don't

- Do: Inset dividers align with text, not icons.
- Don't: Do not combine divider + card outline + spacing for the same separation.

## Checklist

- [ ] Variant chosen by interaction, not silhouette
- [ ] All reachable states implemented or explicitly out of scope
- [ ] Token roles only, no hardcoded colors/sizes copied from defaults
- [ ] Accessible name, state, focus, and target size verified
- [ ] Long localized labels, font scaling/zoom, dark and dynamic color checked
- [ ] Platform symbol and opt-in verified on the resolved version

## Stop conditions

Stop if removing it changes nothing — remove it.

## Sources

- Material 3 component guidance: https://m3.material.io/components/divider/overview
- Source catalog and freshness rules: [sources](../sources.md)
