# Sliders

Read this file when the task names or implies this component. Decision rules first, platform mapping last. Token values live in [style tokens](../style-tokens.md); this file names roles only.

## When to use

Choosing a value or range on a continuum (volume, brightness, price range).

## When not to use

Not for precise numeric entry and not for small discrete sets (segmented/stepper).

## Variants

Continuous, discrete (steps), range, centered, vertical (where supported); Expressive shapes/icons.

## Anatomy

Track, active track, thumb, optional value indicator, stop indicators, inset icon.

## States

[SHOULD: official] Cover every reachable state, not only the resting one: Resting, hovered, focused, pressed/dragging, disabled; value tooltip while dragging.

## Token roles

Active track primary; inactive surface-container-highest; thumb primary. Use semantic foreground/background pairs; do not hardcode colors. See [color](../color.md) and [style tokens](../style-tokens.md).

## Accessibility

[MUST: platform/a11y] Value and range announced; keyboard arrows/Home/End; label names the quantity and unit. Touch targets are 48dp on Android; visible focus and keyboard operation are required on desktop/web. See [accessibility](../accessibility.md).

## Platform mapping

Verify the exact symbol and opt-in on the resolved library version before writing code; a stable artifact can contain experimental symbols. See [version snapshot](../version-snapshot.md).

- **Compose (Android):** Slider, RangeSlider.
- **Web:** md-slider. Material Web (`@material/web`) is in maintenance mode; check [web](../web.md) before choosing it for new work.
- **Slint:** M3Slider, M3CenteredSlider, M3VerticalSlider, M3RangeSlider. Import from `@material` (material-slint); Slint language questions go to the official Slint docs, not this skill. See [slint](../slint.md).

## Do / don't

- Do: Show the current value near the slider when it matters.
- Don't: Do not use a slider for 2–3 options.

## Checklist

- [ ] Variant chosen by interaction, not silhouette
- [ ] All reachable states implemented or explicitly out of scope
- [ ] Token roles only, no hardcoded colors/sizes copied from defaults
- [ ] Accessible name, state, focus, and target size verified
- [ ] Long localized labels, font scaling/zoom, dark and dynamic color checked
- [ ] Platform symbol and opt-in verified on the resolved version

## Stop conditions

Stop if exact entry is required — text field with validation.

## Sources

- Material 3 component guidance: https://m3.material.io/components/sliders/overview
- Source catalog and freshness rules: [sources](../sources.md)
