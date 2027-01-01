# Navigation drawer

Read this file when the task names or implies this component. Decision rules first, platform mapping last. Token values live in [style tokens](../style-tokens.md); this file names roles only.

## When to use

Many top-level destinations or destination groups, modal on compact, permanent on expanded.

## When not to use

Not for 3–5 destinations on compact (navigation bar) and not for contextual actions.

## Variants

Modal, standard/permanent; Expressive collapsed variants.

## Anatomy

Header (account/title), destination items with icons/labels/badges, dividers, groups.

## States

[SHOULD: official] Cover every reachable state, not only the resting one: Open/closed (modal), selected destination, hovered, focused.

## Token roles

surface-container-low / on-surface; selected secondary-container. Use semantic foreground/background pairs; do not hardcode colors. See [color](../color.md) and [style tokens](../style-tokens.md).

## Accessibility

[MUST: platform/a11y] Modal drawer traps focus and closes on escape/scrim; permanent drawer is a landmark; selected destination announced. Touch targets are 48dp on Android; visible focus and keyboard operation are required on desktop/web. See [accessibility](../accessibility.md).

## Platform mapping

Verify the exact symbol and opt-in on the resolved library version before writing code; a stable artifact can contain experimental symbols. See [version snapshot](../version-snapshot.md).

- **Compose (Android):** ModalNavigationDrawer, PermanentNavigationDrawer, NavigationDrawerItem.
- **Web:** No @material/web drawer. Material Web (`@material/web`) is in maintenance mode; check [web](../web.md) before choosing it for new work.
- **Slint:** M3NavigationDrawer, M3PermanentDrawer. Import from `@material` (material-slint); Slint language questions go to the official Slint docs, not this skill. See [slint](../slint.md).

## Do / don't

- Do: Group destinations with labels; keep the current destination highlighted.
- Don't: Do not hide the only path to primary destinations behind a modal drawer on expanded windows.

## Checklist

- [ ] Variant chosen by interaction, not silhouette
- [ ] All reachable states implemented or explicitly out of scope
- [ ] Token roles only, no hardcoded colors/sizes copied from defaults
- [ ] Accessible name, state, focus, and target size verified
- [ ] Long localized labels, font scaling/zoom, dark and dynamic color checked
- [ ] Platform symbol and opt-in verified on the resolved version

## Stop conditions

Stop if destinations fit a bar/rail at the target width.

## Sources

- Material 3 component guidance: https://m3.material.io/components/navigation-drawer/overview
- Source catalog and freshness rules: [sources](../sources.md)
