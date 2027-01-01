# Navigation rail

Read this file when the task names or implies this component. Decision rules first, platform mapping last. Token values live in [style tokens](../style-tokens.md); this file names roles only.

## When to use

Top-level destinations on medium/expanded windows, optionally with FAB and menu.

## When not to use

Not on compact phones as the primary pattern.

## Variants

Standard rail; collapsed/expanded rail (Expressive).

## Anatomy

Menu/FAB at top, destinations, optional bottom actions.

## States

[SHOULD: official] Cover every reachable state, not only the resting one: Selected, hovered, focused, pressed; expanded shows labels.

## Token roles

surface / on-surface-variant; selected indicator secondary-container. Use semantic foreground/background pairs; do not hardcode colors. See [color](../color.md) and [style tokens](../style-tokens.md).

## Accessibility

[MUST: platform/a11y] Same destination semantics as navigation bar; expanded state announced if toggleable. Touch targets are 48dp on Android; visible focus and keyboard operation are required on desktop/web. See [accessibility](../accessibility.md).

## Platform mapping

Verify the exact symbol and opt-in on the resolved library version before writing code; a stable artifact can contain experimental symbols. See [version snapshot](../version-snapshot.md).

- **Compose (Android):** NavigationRail, NavigationRailItem; WideNavigationRail (Expressive, verify).
- **Web:** No @material/web rail. Material Web (`@material/web`) is in maintenance mode; check [web](../web.md) before choosing it for new work.
- **Slint:** M3NavigationRail; M3NavigationSuiteScaffold switches bar/rail/drawer by width class. Import from `@material` (material-slint); Slint language questions go to the official Slint docs, not this skill. See [slint](../slint.md).

## Do / don't

- Do: Switch bar→rail→drawer by window width class, not device name.
- Don't: Do not duplicate the same destinations in rail and drawer simultaneously.

## Checklist

- [ ] Variant chosen by interaction, not silhouette
- [ ] All reachable states implemented or explicitly out of scope
- [ ] Token roles only, no hardcoded colors/sizes copied from defaults
- [ ] Accessible name, state, focus, and target size verified
- [ ] Long localized labels, font scaling/zoom, dark and dynamic color checked
- [ ] Platform symbol and opt-in verified on the resolved version

## Stop conditions

Stop if width is compact — navigation bar.

## Sources

- Material 3 component guidance: https://m3.material.io/components/navigation-rail/overview
- Source catalog and freshness rules: [sources](../sources.md)
