# Navigation bar

Read this file when the task names or implies this component. Decision rules first, platform mapping last. Token values live in [style tokens](../style-tokens.md); this file names roles only.

## When to use

Switching between 3–5 top-level destinations on compact screens.

## When not to use

Not for actions, not for 2 or 6+ destinations, not alongside a bottom app bar.

## Variants

Standard; short navigation bar (Expressive) for compact height.

## Anatomy

Destination icon + label, active indicator pill, optional badge.

## States

[SHOULD: official] Cover every reachable state, not only the resting one: Selected, unselected, hovered, focused, pressed, badge updates.

## Token roles

surface-container; selected icon on-secondary-container over secondary-container indicator. Use semantic foreground/background pairs; do not hardcode colors. See [color](../color.md) and [style tokens](../style-tokens.md).

## Accessibility

[MUST: platform/a11y] Destinations are tabs semantics; labels always visible; badge counts in the destination description. Touch targets are 48dp on Android; visible focus and keyboard operation are required on desktop/web. See [accessibility](../accessibility.md).

## Platform mapping

Verify the exact symbol and opt-in on the resolved library version before writing code; a stable artifact can contain experimental symbols. See [version snapshot](../version-snapshot.md).

- **Compose (Android):** NavigationBar, NavigationBarItem; ShortNavigationBar (Expressive, verify).
- **Web:** No @material/web navigation bar. Material Web (`@material/web`) is in maintenance mode; check [web](../web.md) before choosing it for new work.
- **Slint:** M3NavigationBar, M3ShortNavigationBar with M3NavDestination/M3NavItem. Import from `@material` (material-slint); Slint language questions go to the official Slint docs, not this skill. See [slint](../slint.md).

## Do / don't

- Do: Keep destinations stable across the app; preserve per-destination state.
- Don't: Do not change destinations per screen.

## Checklist

- [ ] Variant chosen by interaction, not silhouette
- [ ] All reachable states implemented or explicitly out of scope
- [ ] Token roles only, no hardcoded colors/sizes copied from defaults
- [ ] Accessible name, state, focus, and target size verified
- [ ] Long localized labels, font scaling/zoom, dark and dynamic color checked
- [ ] Platform symbol and opt-in verified on the resolved version

## Stop conditions

Stop if destinations exceed five — drawer or rail with overflow pattern.

## Sources

- Material 3 component guidance: https://m3.material.io/components/navigation-bar/overview
- Source catalog and freshness rules: [sources](../sources.md)
