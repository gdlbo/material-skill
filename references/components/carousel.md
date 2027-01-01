# Carousel

Read this file when the task names or implies this component. Decision rules first, platform mapping last. Token values live in [style tokens](../style-tokens.md); this file names roles only.

## When to use

Browsing a horizontal set of visual items (media, highlights) with peek of the next item.

## When not to use

Not for text lists, not for critical content that must all be seen, not auto-playing.

## Variants

Multi-browse, uncontained, hero; full-screen variant for media.

## Anatomy

Items with varying widths, optional label below/overlay.

## States

[SHOULD: official] Cover every reachable state, not only the resting one: Scrolled positions, focused item, pressed.

## Token roles

Surface containers per item; label on-surface. Use semantic foreground/background pairs; do not hardcode colors. See [color](../color.md) and [style tokens](../style-tokens.md).

## Accessibility

[MUST: platform/a11y] Items are focusable in order; provide a list/grid alternative or position announcement; respect reduced motion (no auto-advance). Touch targets are 48dp on Android; visible focus and keyboard operation are required on desktop/web. See [accessibility](../accessibility.md).

## Platform mapping

Verify the exact symbol and opt-in on the resolved library version before writing code; a stable artifact can contain experimental symbols. See [version snapshot](../version-snapshot.md).

- **Compose (Android):** Carousel APIs (verify artifact/opt-in on resolved version).
- **Web:** No @material/web carousel. Material Web (`@material/web`) is in maintenance mode; check [web](../web.md) before choosing it for new work.
- **Slint:** M3Carousel with M3CarouselItem. Import from `@material` (material-slint); Slint language questions go to the official Slint docs, not this skill. See [slint](../slint.md).

## Do / don't

- Do: Show a peek so scrollability is discoverable.
- Don't: Do not hide primary navigation in a carousel.

## Checklist

- [ ] Variant chosen by interaction, not silhouette
- [ ] All reachable states implemented or explicitly out of scope
- [ ] Token roles only, no hardcoded colors/sizes copied from defaults
- [ ] Accessible name, state, focus, and target size verified
- [ ] Long localized labels, font scaling/zoom, dark and dynamic color checked
- [ ] Platform symbol and opt-in verified on the resolved version

## Stop conditions

Stop if items need comparison side by side — use a grid.

## Sources

- Material 3 component guidance: https://m3.material.io/components/carousel/overview
- Source catalog and freshness rules: [sources](../sources.md)
