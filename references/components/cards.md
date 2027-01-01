# Cards

Read this file when the task names or implies this component. Decision rules first, platform mapping last. Token values live in [style tokens](../style-tokens.md); this file names roles only.

## When to use

Grouping one subject's content and actions as a single tappable or readable unit.

## When not to use

Not as generic page containers, not nested, and not for every row of a list.

## Variants

Elevated, filled, outlined; Expressive media/hero layouts.

## Anatomy

Optional media, headline, supporting text, actions row.

## States

[SHOULD: official] Cover every reachable state, not only the resting one: Resting, hovered, focused, pressed (interactive), selected, disabled.

## Token roles

Elevated/filled: surface-container variants; outlined: surface + outline-variant; text on-surface/on-surface-variant. Use semantic foreground/background pairs; do not hardcode colors. See [color](../color.md) and [style tokens](../style-tokens.md).

## Accessibility

[MUST: platform/a11y] Whole-card click needs one clear label; inner actions remain separately reachable; do not make non-interactive cards focusable. Touch targets are 48dp on Android; visible focus and keyboard operation are required on desktop/web. See [accessibility](../accessibility.md).

## Platform mapping

Verify the exact symbol and opt-in on the resolved library version before writing code; a stable artifact can contain experimental symbols. See [version snapshot](../version-snapshot.md).

- **Compose (Android):** Card, ElevatedCard, OutlinedCard.
- **Web:** No stable md-card in @material/web; token-build. Material Web (`@material/web`) is in maintenance mode; check [web](../web.md) before choosing it for new work.
- **Slint:** M3Card, M3InteractiveCard (CardVariant). Import from `@material` (material-slint); Slint language questions go to the official Slint docs, not this skill. See [slint](../slint.md).

## Do / don't

- Do: One subject per card; alignment and spacing before more containers (containment budget).
- Don't: No cards inside cards; no outline plus shadow plus fill at once.

## Checklist

- [ ] Variant chosen by interaction, not silhouette
- [ ] All reachable states implemented or explicitly out of scope
- [ ] Token roles only, no hardcoded colors/sizes copied from defaults
- [ ] Accessible name, state, focus, and target size verified
- [ ] Long localized labels, font scaling/zoom, dark and dynamic color checked
- [ ] Platform symbol and opt-in verified on the resolved version

## Stop conditions

Stop if the card contains a scrollable region or a form.

## Sources

- Material 3 component guidance: https://m3.material.io/components/cards/overview
- Source catalog and freshness rules: [sources](../sources.md)
