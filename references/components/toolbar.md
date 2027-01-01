# Toolbar

Read this file when the task names or implies this component. Decision rules first, platform mapping last. Token values live in [style tokens](../style-tokens.md); this file names roles only.

## When to use

A floating or docked row of contextual actions for the current content (Expressive).

## When not to use

Not for top-level navigation and not a second app bar.

## Variants

Floating (horizontal/vertical), docked; with FAB slot variants.

## Anatomy

Container, icon actions, optional FAB, dividers.

## States

[SHOULD: official] Cover every reachable state, not only the resting one: Resting, hovered/focused actions, pressed, hidden on scroll where designed.

## Token roles

surface-container / on-surface-variant icons; FAB primary-container. Use semantic foreground/background pairs; do not hardcode colors. See [color](../color.md) and [style tokens](../style-tokens.md).

## Accessibility

[MUST: platform/a11y] Toolbar role with arrow-key navigation on desktop/web; every action labeled. Touch targets are 48dp on Android; visible focus and keyboard operation are required on desktop/web. See [accessibility](../accessibility.md).

## Platform mapping

Verify the exact symbol and opt-in on the resolved library version before writing code; a stable artifact can contain experimental symbols. See [version snapshot](../version-snapshot.md).

- **Compose (Android):** HorizontalFloatingToolbar, VerticalFloatingToolbar, DockedToolbar (Expressive; verify opt-in).
- **Web:** Labs only in @material/web; verify. Material Web (`@material/web`) is in maintenance mode; check [web](../web.md) before choosing it for new work.
- **Slint:** M3FloatingToolbar, M3VerticalFloatingToolbar, M3DockedToolbar. Import from `@material` (material-slint); Slint language questions go to the official Slint docs, not this skill. See [slint](../slint.md).

## Do / don't

- Do: Keep actions contextual to visible content; hide/show with scroll deliberately.
- Don't: Do not duplicate app-bar actions in the toolbar.

## Checklist

- [ ] Variant chosen by interaction, not silhouette
- [ ] All reachable states implemented or explicitly out of scope
- [ ] Token roles only, no hardcoded colors/sizes copied from defaults
- [ ] Accessible name, state, focus, and target size verified
- [ ] Long localized labels, font scaling/zoom, dark and dynamic color checked
- [ ] Platform symbol and opt-in verified on the resolved version

## Stop conditions

Stop if actions are destinations — navigation components.

## Sources

- Material 3 component guidance: https://m3.material.io/components/toolbars/overview
- Source catalog and freshness rules: [sources](../sources.md)
