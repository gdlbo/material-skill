# Bottom app bar

Read this file when the task names or implies this component. Decision rules first, platform mapping last. Token values live in [style tokens](../style-tokens.md); this file names roles only.

## When to use

A few actions plus an optional FAB anchored at the bottom of compact screens.

## When not to use

Avoid when a navigation bar is present; never combine both.

## Variants

Standard with optional FAB cutout alignment.

## Anatomy

Action icons row, optional FAB.

## States

[SHOULD: official] Cover every reachable state, not only the resting one: Resting, scrolled, pressed/focused.

## Token roles

surface-container / on-surface; FAB uses primary-container. Use semantic foreground/background pairs; do not hardcode colors. See [color](../color.md) and [style tokens](../style-tokens.md).

## Accessibility

[MUST: platform/a11y] Actions labeled, 48dp; FAB label describes the primary creation action. Touch targets are 48dp on Android; visible focus and keyboard operation are required on desktop/web. See [accessibility](../accessibility.md).

## Platform mapping

Verify the exact symbol and opt-in on the resolved library version before writing code; a stable artifact can contain experimental symbols. See [version snapshot](../version-snapshot.md).

- **Compose (Android):** BottomAppBar with floatingActionButton slot.
- **Web:** No @material/web component; token-built or framework equivalent. Material Web (`@material/web`) is in maintenance mode; check [web](../web.md) before choosing it for new work.
- **Slint:** No dedicated component; M3Dock / M3DockedToolbar is the closest pattern — say so, do not invent a bottom app bar. Import from `@material` (material-slint); Slint language questions go to the official Slint docs, not this skill. See [slint](../slint.md).

## Do / don't

- Do: Use for contextual actions on a detail screen.
- Don't: Do not use for destination switching; that is the navigation bar.

## Checklist

- [ ] Variant chosen by interaction, not silhouette
- [ ] All reachable states implemented or explicitly out of scope
- [ ] Token roles only, no hardcoded colors/sizes copied from defaults
- [ ] Accessible name, state, focus, and target size verified
- [ ] Long localized labels, font scaling/zoom, dark and dynamic color checked
- [ ] Platform symbol and opt-in verified on the resolved version

## Stop conditions

Stop if destinations and actions would compete in one bottom region.

## Sources

- Material 3 component guidance: https://m3.material.io/components/bottom-app-bar/overview
- Source catalog and freshness rules: [sources](../sources.md)
