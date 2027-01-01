# Top app bar

Read this file when the task names or implies this component. Decision rules first, platform mapping last. Token values live in [style tokens](../style-tokens.md); this file names roles only.

## When to use

Screen title, primary navigation affordance, and a few top-level actions for the current destination.

## When not to use

Do not use as a generic toolbar for in-content actions, and do not stack two app bars.

## Variants

Small, medium, large, and center-aligned (compact only); scroll behavior collapses medium/large to small.

## Anatomy

Navigation icon, title, action icons, optional overflow; medium/large add a second title row.

## States

[SHOULD: official] Cover every reachable state, not only the resting one: Resting, scrolled (surface-container fill), pressed/focused actions.

## Token roles

surface / on-surface; scrolled: surface-container; actions on-surface-variant. Use semantic foreground/background pairs; do not hardcode colors. See [color](../color.md) and [style tokens](../style-tokens.md).

## Accessibility

[MUST: platform/a11y] Title is a heading; every icon action has a label and 48dp target; keep title visible when collapsed. Touch targets are 48dp on Android; visible focus and keyboard operation are required on desktop/web. See [accessibility](../accessibility.md).

## Platform mapping

Verify the exact symbol and opt-in on the resolved library version before writing code; a stable artifact can contain experimental symbols. See [version snapshot](../version-snapshot.md).

- **Compose (Android):** TopAppBar / MediumTopAppBar / LargeTopAppBar / CenterAlignedTopAppBar with scrollBehavior.
- **Web:** No @material/web top app bar (maintenance mode); build from tokens or use the framework's app bar. Material Web (`@material/web`) is in maintenance mode; check [web](../web.md) before choosing it for new work.
- **Slint:** M3TopAppBar (TopAppBarVariant). Import from `@material` (material-slint); Slint language questions go to the official Slint docs, not this skill. See [slint](../slint.md).

## Do / don't

- Do: Keep at most 3 visible actions, rest in overflow.
- Don't: Do not put search input or tabs inside the bar; use search / tabs below it.

## Checklist

- [ ] Variant chosen by interaction, not silhouette
- [ ] All reachable states implemented or explicitly out of scope
- [ ] Token roles only, no hardcoded colors/sizes copied from defaults
- [ ] Accessible name, state, focus, and target size verified
- [ ] Long localized labels, font scaling/zoom, dark and dynamic color checked
- [ ] Platform symbol and opt-in verified on the resolved version

## Stop conditions

Stop if the screen already has a navigation rail/drawer header duplicating the title.

## Sources

- Material 3 component guidance: https://m3.material.io/components/top-app-bar/overview
- Source catalog and freshness rules: [sources](../sources.md)
