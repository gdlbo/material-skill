# Text fields

Read this file when the task names or implies this component. Decision rules first, platform mapping last. Token values live in [style tokens](../style-tokens.md); this file names roles only.

## When to use

Entering and editing text: names, messages, search-like input, form values.

## When not to use

Not for choosing from a fixed set (menu/select) and not as a button.

## Variants

Filled, outlined; single-line, multi-line/text area; Expressive shapes; password variant.

## Anatomy

Container, label, input, leading/trailing icons, supporting/error text, character counter.

## States

[SHOULD: official] Cover every reachable state, not only the resting one: Enabled, focused, hovered, disabled, read-only, error, with/without value.

## Token roles

Filled: surface-container-highest; outlined: outline (primary when focused); error role for error state. Use semantic foreground/background pairs; do not hardcode colors. See [color](../color.md) and [style tokens](../style-tokens.md).

## Accessibility

[MUST: platform/a11y] Label always visible (not placeholder-only); error text linked and announced; IME/insets handled; autofill hints set. Touch targets are 48dp on Android; visible focus and keyboard operation are required on desktop/web. See [accessibility](../accessibility.md).

## Platform mapping

Verify the exact symbol and opt-in on the resolved library version before writing code; a stable artifact can contain experimental symbols. See [version snapshot](../version-snapshot.md).

- **Compose (Android):** TextField, OutlinedTextField, BasicTextField for custom; state-based TextFieldState APIs on newer lines — verify resolved version.
- **Web:** md-filled-text-field, md-outlined-text-field. Material Web (`@material/web`) is in maintenance mode; check [web](../web.md) before choosing it for new work.
- **Slint:** M3TextField (TextFieldVariant), M3TextArea; M3Select for fixed choices. Import from `@material` (material-slint); Slint language questions go to the official Slint docs, not this skill. See [slint](../slint.md).

## Do / don't

- Do: Validate on blur/submit, explain errors inline, keep input recoverable.
- Don't: Do not clear the field on error; do not use placeholder as the label.

## Checklist

- [ ] Variant chosen by interaction, not silhouette
- [ ] All reachable states implemented or explicitly out of scope
- [ ] Token roles only, no hardcoded colors/sizes copied from defaults
- [ ] Accessible name, state, focus, and target size verified
- [ ] Long localized labels, font scaling/zoom, dark and dynamic color checked
- [ ] Platform symbol and opt-in verified on the resolved version

## Stop conditions

Stop if the value comes from a fixed list — select/menu.

## Sources

- Material 3 component guidance: https://m3.material.io/components/text-fields/overview
- Source catalog and freshness rules: [sources](../sources.md)
