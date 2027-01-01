# Split button

Read this file when the task names or implies this component. Decision rules first, platform mapping last. Token values live in [style tokens](../style-tokens.md); this file names roles only.

## When to use

A primary action plus a menu of closely related variants of that action.

## When not to use

Not when the variants are unrelated commands (menu) or equally likely (button group).

## Variants

Filled/tonal/outlined/elevated; Expressive sizes.

## Anatomy

Leading action segment, trailing menu segment with chevron.

## States

[SHOULD: official] Cover every reachable state, not only the resting one: Pressed per segment, menu expanded, focused, disabled.

## Token roles

Matches the contained button variant; divider uses outline-variant. Use semantic foreground/background pairs; do not hardcode colors. See [color](../color.md) and [style tokens](../style-tokens.md).

## Accessibility

[MUST: platform/a11y] Leading segment label is the default action; chevron labeled 'More options for <action>'; menu follows menu keyboard rules. Touch targets are 48dp on Android; visible focus and keyboard operation are required on desktop/web. See [accessibility](../accessibility.md).

## Platform mapping

Verify the exact symbol and opt-in on the resolved library version before writing code; a stable artifact can contain experimental symbols. See [version snapshot](../version-snapshot.md).

- **Compose (Android):** SplitButton (Expressive; verify opt-in).
- **Web:** md-gb-split-button is labs in @material/web 2.5.0; verify before use. Material Web (`@material/web`) is in maintenance mode; check [web](../web.md) before choosing it for new work.
- **Slint:** M3SplitButton. Import from `@material` (material-slint); Slint language questions go to the official Slint docs, not this skill. See [slint](../slint.md).

## Do / don't

- Do: Default action must be the most frequent variant.
- Don't: Do not hide the only path to a destructive variant behind the chevron without confirmation.

## Checklist

- [ ] Variant chosen by interaction, not silhouette
- [ ] All reachable states implemented or explicitly out of scope
- [ ] Token roles only, no hardcoded colors/sizes copied from defaults
- [ ] Accessible name, state, focus, and target size verified
- [ ] Long localized labels, font scaling/zoom, dark and dynamic color checked
- [ ] Platform symbol and opt-in verified on the resolved version

## Stop conditions

Stop if users must open the menu every time — the default is wrong.

## Sources

- Material 3 component guidance: https://m3.material.io/components/split-button/overview
- Source catalog and freshness rules: [sources](../sources.md)
