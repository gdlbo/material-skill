# Tabs

Read this file when the task names or implies this component. Decision rules first, platform mapping last. Token values live in [style tokens](../style-tokens.md); this file names roles only.

## When to use

Switching between related views of the same context (sections of a screen).

## When not to use

Not for top-level app destinations (navigation bar/rail) and not for steps in a flow.

## Variants

Primary (with icon+label), secondary (nested content); fixed/scrollable; Expressive shapes.

## Anatomy

Tab row, indicator, optional badge, content pager.

## States

[SHOULD: official] Cover every reachable state, not only the resting one: Selected, unselected, hovered, focused, pressed, disabled.

## Token roles

Selected: primary label/indicator; unselected on-surface-variant; divider outline-variant. Use semantic foreground/background pairs; do not hardcode colors. See [color](../color.md) and [style tokens](../style-tokens.md).

## Accessibility

[MUST: platform/a11y] Tablist keyboard pattern; selected tab announced; content labelled by its tab. Touch targets are 48dp on Android; visible focus and keyboard operation are required on desktop/web. See [accessibility](../accessibility.md).

## Platform mapping

Verify the exact symbol and opt-in on the resolved library version before writing code; a stable artifact can contain experimental symbols. See [version snapshot](../version-snapshot.md).

- **Compose (Android):** PrimaryTabRow, SecondaryTabRow, Tab; HorizontalPager sync where used.
- **Web:** md-tabs, md-primary-tab, md-secondary-tab. Material Web (`@material/web`) is in maintenance mode; check [web](../web.md) before choosing it for new work.
- **Slint:** M3PrimaryTabs, M3SecondaryTabs. Import from `@material` (material-slint); Slint language questions go to the official Slint docs, not this skill. See [slint](../slint.md).

## Do / don't

- Do: Keep tab labels short; preserve scroll/state per tab where expected.
- Don't: Do not nest primary tabs inside primary tabs.

## Checklist

- [ ] Variant chosen by interaction, not silhouette
- [ ] All reachable states implemented or explicitly out of scope
- [ ] Token roles only, no hardcoded colors/sizes copied from defaults
- [ ] Accessible name, state, focus, and target size verified
- [ ] Long localized labels, font scaling/zoom, dark and dynamic color checked
- [ ] Platform symbol and opt-in verified on the resolved version

## Stop conditions

Stop if tabs change the app destination — navigation components.

## Sources

- Material 3 component guidance: https://m3.material.io/components/tabs/overview
- Source catalog and freshness rules: [sources](../sources.md)
