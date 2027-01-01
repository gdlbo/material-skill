# Floating action button

Read this file when the task names or implies this component. Decision rules first, platform mapping last. Token values live in [style tokens](../style-tokens.md); this file names roles only.

## When to use

The single most important creation/action on a screen, reachable by thumb.

## When not to use

Not for minor or destructive actions; not on every screen by default.

## Variants

Small, medium, large; extended FAB with label; FAB menu (Expressive) for a small set of related actions.

## Anatomy

Container, icon, optional label (extended).

## States

[SHOULD: official] Cover every reachable state, not only the resting one: Resting, hovered, focused, pressed; menu adds expanded/collapsed.

## Token roles

primary-container / on-primary-container; menu items surface-container-high. Use semantic foreground/background pairs; do not hardcode colors. See [color](../color.md) and [style tokens](../style-tokens.md).

## Accessibility

[MUST: platform/a11y] Label describes the action ('New message'), not 'FAB'; extended label preferred when meaning is not universal. Touch targets are 48dp on Android; visible focus and keyboard operation are required on desktop/web. See [accessibility](../accessibility.md).

## Platform mapping

Verify the exact symbol and opt-in on the resolved library version before writing code; a stable artifact can contain experimental symbols. See [version snapshot](../version-snapshot.md).

- **Compose (Android):** FloatingActionButton, ExtendedFloatingActionButton, FloatingActionButtonMenu (Expressive).
- **Web:** md-fab, md-branded-fab. Material Web (`@material/web`) is in maintenance mode; check [web](../web.md) before choosing it for new work.
- **Slint:** M3Fab, M3ExtendedFab, M3FabMenu with M3FabMenuItem (FabSize/FabTone). Import from `@material` (material-slint); Slint language questions go to the official Slint docs, not this skill. See [slint](../slint.md).

## Do / don't

- Do: Hide or shrink on scroll only if the action stays reachable.
- Don't: Do not place a FAB over a bottom app bar action row without the app-bar slot.

## Checklist

- [ ] Variant chosen by interaction, not silhouette
- [ ] All reachable states implemented or explicitly out of scope
- [ ] Token roles only, no hardcoded colors/sizes copied from defaults
- [ ] Accessible name, state, focus, and target size verified
- [ ] Long localized labels, font scaling/zoom, dark and dynamic color checked
- [ ] Platform symbol and opt-in verified on the resolved version

## Stop conditions

Stop if the action is not the screen's primary creation path.

## Sources

- Material 3 component guidance: https://m3.material.io/components/floating-action-button/overview
- Source catalog and freshness rules: [sources](../sources.md)
