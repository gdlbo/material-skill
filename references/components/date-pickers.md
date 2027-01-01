# Date pickers

Read this file when the task names or implies this component. Decision rules first, platform mapping last. Token values live in [style tokens](../style-tokens.md); this file names roles only.

## When to use

Choosing a date or date range with calendar context.

## When not to use

Not for dates the user knows by heart and types faster (birthdate) — offer input.

## Variants

Modal calendar, modal input, docked (desktop); range variant.

## Anatomy

Header with selected date, calendar grid, actions; input variant has text field.

## States

[SHOULD: official] Cover every reachable state, not only the resting one: Selected day, today, disabled days, focused day, error (input).

## Token roles

Selected: primary/on-primary; today: primary outline; surface-container-high dialog. Use semantic foreground/background pairs; do not hardcode colors. See [color](../color.md) and [style tokens](../style-tokens.md).

## Accessibility

[MUST: platform/a11y] Calendar is keyboard navigable; selected date announced in full; input variant validates and explains format. Touch targets are 48dp on Android; visible focus and keyboard operation are required on desktop/web. See [accessibility](../accessibility.md).

## Platform mapping

Verify the exact symbol and opt-in on the resolved library version before writing code; a stable artifact can contain experimental symbols. See [version snapshot](../version-snapshot.md).

- **Compose (Android):** DatePicker, DatePickerDialog, DateRangePicker with rememberDatePickerState.
- **Web:** No @material/web date picker; use native input or framework picker. Material Web (`@material/web`) is in maintenance mode; check [web](../web.md) before choosing it for new work.
- **Slint:** M3DatePicker, M3DatePickerPopup. Import from `@material` (material-slint); Slint language questions go to the official Slint docs, not this skill. See [slint](../slint.md).

## Do / don't

- Do: Offer text input alongside the calendar where typing is faster.
- Don't: Do not disable past/future dates without saying why.

## Checklist

- [ ] Variant chosen by interaction, not silhouette
- [ ] All reachable states implemented or explicitly out of scope
- [ ] Token roles only, no hardcoded colors/sizes copied from defaults
- [ ] Accessible name, state, focus, and target size verified
- [ ] Long localized labels, font scaling/zoom, dark and dynamic color checked
- [ ] Platform symbol and opt-in verified on the resolved version

## Stop conditions

Stop if the value is a duration or relative offset, not a calendar date.

## Sources

- Material 3 component guidance: https://m3.material.io/components/date-pickers/overview
- Source catalog and freshness rules: [sources](../sources.md)
