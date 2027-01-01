# Side sheets

Read this file when the task names or implies this component. Decision rules first, platform mapping last. Token values live in [style tokens](../style-tokens.md); this file names roles only.

## When to use

Supplementary content or a contextual task beside main content on expanded windows; modal variant on compact.

## When not to use

Not as a second navigation drawer.

## Variants

Modal, standard (docked).

## Anatomy

Header with title/close, content, actions.

## States

[SHOULD: official] Cover every reachable state, not only the resting one: Open/closed, focused, dismissed.

## Token roles

surface-container-low / on-surface; divider outline-variant when docked. Use semantic foreground/background pairs; do not hardcode colors. See [color](../color.md) and [style tokens](../style-tokens.md).

## Accessibility

[MUST: platform/a11y] Close action labeled; modal variant traps focus; standard variant does not steal focus on open. Touch targets are 48dp on Android; visible focus and keyboard operation are required on desktop/web. See [accessibility](../accessibility.md).

## Platform mapping

Verify the exact symbol and opt-in on the resolved library version before writing code; a stable artifact can contain experimental symbols. See [version snapshot](../version-snapshot.md).

- **Compose (Android):** Side sheet patterns via ModalDrawer-like APIs — verify on resolved version; often custom.
- **Web:** No @material/web side sheet. Material Web (`@material/web`) is in maintenance mode; check [web](../web.md) before choosing it for new work.
- **Slint:** M3SideSheet, M3StandardSideSheet. Import from `@material` (material-slint); Slint language questions go to the official Slint docs, not this skill. See [slint](../slint.md).

## Do / don't

- Do: Use for details/filters that benefit from seeing main content.
- Don't: Do not duplicate the main screen's primary actions in the sheet.

## Checklist

- [ ] Variant chosen by interaction, not silhouette
- [ ] All reachable states implemented or explicitly out of scope
- [ ] Token roles only, no hardcoded colors/sizes copied from defaults
- [ ] Accessible name, state, focus, and target size verified
- [ ] Long localized labels, font scaling/zoom, dark and dynamic color checked
- [ ] Platform symbol and opt-in verified on the resolved version

## Stop conditions

Stop on compact if a bottom sheet fits the task better.

## Sources

- Material 3 component guidance: https://m3.material.io/components/side-sheets/overview
- Source catalog and freshness rules: [sources](../sources.md)
