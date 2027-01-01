# Bottom sheets

Read this file when the task names or implies this component. Decision rules first, platform mapping last. Token values live in [style tokens](../style-tokens.md); this file names roles only.

## When to use

Contextual task or options anchored to the bottom, modal or standard (coexists with content).

## When not to use

Not for blocking decisions (dialog) and not for full flows on expanded windows (side sheet/dialog).

## Variants

Modal, standard; Expressive shapes; drag handle.

## Anatomy

Drag handle, optional header, content, actions.

## States

[SHOULD: official] Cover every reachable state, not only the resting one: Hidden, partially/fully expanded, dragging, dismissed.

## Token roles

surface-container-low / on-surface; scrim for modal. Use semantic foreground/background pairs; do not hardcode colors. See [color](../color.md) and [style tokens](../style-tokens.md).

## Accessibility

[MUST: platform/a11y] Modal sheet traps focus; drag handle has an accessible expand/collapse action; swipe-to-dismiss has a button equivalent. Touch targets are 48dp on Android; visible focus and keyboard operation are required on desktop/web. See [accessibility](../accessibility.md).

## Platform mapping

Verify the exact symbol and opt-in on the resolved library version before writing code; a stable artifact can contain experimental symbols. See [version snapshot](../version-snapshot.md).

- **Compose (Android):** ModalBottomSheet, BottomSheetScaffold.
- **Web:** No @material/web sheet. Material Web (`@material/web`) is in maintenance mode; check [web](../web.md) before choosing it for new work.
- **Slint:** M3Sheet, M3StandardSheet. Import from `@material` (material-slint); Slint language questions go to the official Slint docs, not this skill. See [slint](../slint.md).

## Do / don't

- Do: Content scrolls inside the sheet; sheet height fits content, not the whole screen by default.
- Don't: Do not put a second scrolling region fighting the sheet drag.

## Checklist

- [ ] Variant chosen by interaction, not silhouette
- [ ] All reachable states implemented or explicitly out of scope
- [ ] Token roles only, no hardcoded colors/sizes copied from defaults
- [ ] Accessible name, state, focus, and target size verified
- [ ] Long localized labels, font scaling/zoom, dark and dynamic color checked
- [ ] Platform symbol and opt-in verified on the resolved version

## Stop conditions

Stop if the task is long-form — full-screen dialog/screen.

## Sources

- Material 3 component guidance: https://m3.material.io/components/bottom-sheets/overview
- Source catalog and freshness rules: [sources](../sources.md)
