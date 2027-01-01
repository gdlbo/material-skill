# Snackbar

Read this file when the task names or implies this component. Decision rules first, platform mapping last. Token values live in [style tokens](../style-tokens.md); this file names roles only.

## When to use

Brief, non-blocking feedback about an action, with at most one action (usually Undo).

## When not to use

Not for errors requiring a decision, not for persistent status (banner), not stacked.

## Variants

Standard with optional action and close.

## Anatomy

Container, supporting text, optional action, optional close icon.

## States

[SHOULD: official] Cover every reachable state, not only the resting one: Shown, action pressed, dismissed (timeout/swipe/close), queued.

## Token roles

inverse-surface / inverse-on-surface; action inverse-primary. Use semantic foreground/background pairs; do not hardcode colors. See [color](../color.md) and [style tokens](../style-tokens.md).

## Accessibility

[MUST: platform/a11y] Announced politely; action reachable by keyboard/switch before timeout; do not auto-dismiss critical undo too fast. Touch targets are 48dp on Android; visible focus and keyboard operation are required on desktop/web. See [accessibility](../accessibility.md).

## Platform mapping

Verify the exact symbol and opt-in on the resolved library version before writing code; a stable artifact can contain experimental symbols. See [version snapshot](../version-snapshot.md).

- **Compose (Android):** SnackbarHost with SnackbarHostState.showSnackbar (duration/actionLabel).
- **Web:** No @material/web snackbar. Material Web (`@material/web`) is in maintenance mode; check [web](../web.md) before choosing it for new work.
- **Slint:** M3Snackbar. Import from `@material` (material-slint); Slint language questions go to the official Slint docs, not this skill. See [slint](../slint.md).

## Do / don't

- Do: One snackbar at a time; queue or replace deliberately.
- Don't: Do not put long text or multiple actions in a snackbar.

## Checklist

- [ ] Variant chosen by interaction, not silhouette
- [ ] All reachable states implemented or explicitly out of scope
- [ ] Token roles only, no hardcoded colors/sizes copied from defaults
- [ ] Accessible name, state, focus, and target size verified
- [ ] Long localized labels, font scaling/zoom, dark and dynamic color checked
- [ ] Platform symbol and opt-in verified on the resolved version

## Stop conditions

Stop if the user must act to proceed — dialog/banner.

## Sources

- Material 3 component guidance: https://m3.material.io/components/snackbar/overview
- Source catalog and freshness rules: [sources](../sources.md)
