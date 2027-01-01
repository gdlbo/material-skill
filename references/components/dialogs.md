# Dialogs

Read this file when the task names or implies this component. Decision rules first, platform mapping last. Token values live in [style tokens](../style-tokens.md); this file names roles only.

## When to use

A short, blocking decision or critical information that must interrupt the flow.

## When not to use

Not for long forms, browsing, or non-blocking feedback (snackbar/banner).

## Variants

Basic, full-screen (compact, complex tasks); Expressive icon/headline layouts.

## Anatomy

Optional icon, headline, supporting text, actions (confirm/dismiss).

## States

[SHOULD: official] Cover every reachable state, not only the resting one: Open, focused action, pressed, dismissed via scrim/back where allowed.

## Token roles

surface-container-high / on-surface; actions primary. Use semantic foreground/background pairs; do not hardcode colors. See [color](../color.md) and [style tokens](../style-tokens.md).

## Accessibility

[MUST: platform/a11y] Focus moves into the dialog and returns on close; headline is the accessible name; escape/back behavior is deliberate. Touch targets are 48dp on Android; visible focus and keyboard operation are required on desktop/web. See [accessibility](../accessibility.md).

## Platform mapping

Verify the exact symbol and opt-in on the resolved library version before writing code; a stable artifact can contain experimental symbols. See [version snapshot](../version-snapshot.md).

- **Compose (Android):** AlertDialog, Dialog, full-screen via DialogProperties usePlatformDefaultWidth=false pattern.
- **Web:** md-dialog. Material Web (`@material/web`) is in maintenance mode; check [web](../web.md) before choosing it for new work.
- **Slint:** M3Dialog, M3SheetDialog, M3FullScreenDialog. Import from `@material` (material-slint); Slint language questions go to the official Slint docs, not this skill. See [slint](../slint.md).

## Do / don't

- Do: Confirm action is a verb; dismiss is 'Cancel', not 'No'.
- Don't: Do not stack dialogs; do not put scrolling lists of choices in a basic dialog (use a sheet/menu).

## Checklist

- [ ] Variant chosen by interaction, not silhouette
- [ ] All reachable states implemented or explicitly out of scope
- [ ] Token roles only, no hardcoded colors/sizes copied from defaults
- [ ] Accessible name, state, focus, and target size verified
- [ ] Long localized labels, font scaling/zoom, dark and dynamic color checked
- [ ] Platform symbol and opt-in verified on the resolved version

## Stop conditions

Stop if the task needs more than a short decision — sheet or full screen.

## Sources

- Material 3 component guidance: https://m3.material.io/components/dialogs/overview
- Source catalog and freshness rules: [sources](../sources.md)
