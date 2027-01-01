# Tooltips

Read this file when the task names or implies this component. Decision rules first, platform mapping last. Token values live in [style tokens](../style-tokens.md); this file names roles only.

## When to use

Short label explaining an icon or control on hover/long-press/focus; rich tooltip adds brief detail and actions.

## When not to use

Not for essential information and not as the only label of a control.

## Variants

Plain, rich (title, text, optional actions).

## Anatomy

Container, text; rich adds headline and action row.

## States

[SHOULD: official] Cover every reachable state, not only the resting one: Shown on hover/focus/long-press, dismissed on move/escape.

## Token roles

inverse-surface / inverse-on-surface (plain); surface-container rich. Use semantic foreground/background pairs; do not hardcode colors. See [color](../color.md) and [style tokens](../style-tokens.md).

## Accessibility

[MUST: platform/a11y] Control still has its own accessible name; tooltip does not trap focus; rich actions reachable. Touch targets are 48dp on Android; visible focus and keyboard operation are required on desktop/web. See [accessibility](../accessibility.md).

## Platform mapping

Verify the exact symbol and opt-in on the resolved library version before writing code; a stable artifact can contain experimental symbols. See [version snapshot](../version-snapshot.md).

- **Compose (Android):** TooltipBox with PlainTooltip/RichTooltip.
- **Web:** No stable @material/web tooltip. Material Web (`@material/web`) is in maintenance mode; check [web](../web.md) before choosing it for new work.
- **Slint:** M3Tooltip, M3RichTooltip. Import from `@material` (material-slint); Slint language questions go to the official Slint docs, not this skill. See [slint](../slint.md).

## Do / don't

- Do: Keep plain tooltips to a few words.
- Don't: Do not put instructions the user must read to proceed in a tooltip.

## Checklist

- [ ] Variant chosen by interaction, not silhouette
- [ ] All reachable states implemented or explicitly out of scope
- [ ] Token roles only, no hardcoded colors/sizes copied from defaults
- [ ] Accessible name, state, focus, and target size verified
- [ ] Long localized labels, font scaling/zoom, dark and dynamic color checked
- [ ] Platform symbol and opt-in verified on the resolved version

## Stop conditions

Stop if the content needs interaction beyond one action — sheet/dialog.

## Sources

- Material 3 component guidance: https://m3.material.io/components/tooltips/overview
- Source catalog and freshness rules: [sources](../sources.md)
