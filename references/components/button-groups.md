# Button groups

Read this file when the task names or implies this component. Decision rules first, platform mapping last. Token values live in [style tokens](../style-tokens.md); this file names roles only.

## When to use

Connected groups of related actions or toggles (Expressive), where the group reads as one control.

## When not to use

Not a dumping ground for unrelated actions; not a substitute for a toolbar.

## Variants

Standard and connected; single/multi-select toggle groups; size/shape variants.

## Anatomy

Segments that morph shape on press/selection, icons and/or labels.

## States

[SHOULD: official] Cover every reachable state, not only the resting one: Selected, pressed (shape morph), hovered, focused, disabled.

## Token roles

Per contained button variant; selected uses the filled/tonal role of the group. Use semantic foreground/background pairs; do not hardcode colors. See [color](../color.md) and [style tokens](../style-tokens.md).

## Accessibility

[MUST: platform/a11y] Group has a label; selection state exposed per segment; keyboard arrows move within the group. Touch targets are 48dp on Android; visible focus and keyboard operation are required on desktop/web. See [accessibility](../accessibility.md).

## Platform mapping

Verify the exact symbol and opt-in on the resolved library version before writing code; a stable artifact can contain experimental symbols. See [version snapshot](../version-snapshot.md).

- **Compose (Android):** ButtonGroup (Expressive APIs; verify opt-in on the resolved version).
- **Web:** Labs only in @material/web; verify before use. Material Web (`@material/web`) is in maintenance mode; check [web](../web.md) before choosing it for new work.
- **Slint:** M3ButtonGroup, M3ToggleButton. Import from `@material` (material-slint); Slint language questions go to the official Slint docs, not this skill. See [slint](../slint.md).

## Do / don't

- Do: Use when actions are peers, e.g. formatting or view toggles.
- Don't: Do not mix navigation and actions in one group.

## Checklist

- [ ] Variant chosen by interaction, not silhouette
- [ ] All reachable states implemented or explicitly out of scope
- [ ] Token roles only, no hardcoded colors/sizes copied from defaults
- [ ] Accessible name, state, focus, and target size verified
- [ ] Long localized labels, font scaling/zoom, dark and dynamic color checked
- [ ] Platform symbol and opt-in verified on the resolved version

## Stop conditions

Stop if the resolved library has no stable group API and a row of buttons suffices.

## Sources

- Material 3 component guidance: https://m3.material.io/components/button-groups/overview
- Source catalog and freshness rules: [sources](../sources.md)
