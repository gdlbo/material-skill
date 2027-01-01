# Badge

Read this file when the task names or implies this component. Decision rules first, platform mapping last. Token values live in [style tokens](../style-tokens.md); this file names roles only.

## When to use

A small count or dot on an icon (usually navigation) signalling unread/new items.

## When not to use

Not for status text, prices, or anything the user must read precisely.

## Variants

Small dot (no number), large with count capped as 999+.

## Anatomy

Container overlaid on icon corner, optional label text.

## States

[SHOULD: official] Cover every reachable state, not only the resting one: Static; updates announce politely.

## Token roles

error / on-error. Use semantic foreground/background pairs; do not hardcode colors. See [color](../color.md) and [style tokens](../style-tokens.md).

## Accessibility

[MUST: platform/a11y] Count is part of the host icon's content description, e.g. 'Inbox, 3 unread'; dot alone means 'new' and must be described. Touch targets are 48dp on Android; visible focus and keyboard operation are required on desktop/web. See [accessibility](../accessibility.md).

## Platform mapping

Verify the exact symbol and opt-in on the resolved library version before writing code; a stable artifact can contain experimental symbols. See [version snapshot](../version-snapshot.md).

- **Compose (Android):** BadgedBox with Badge.
- **Web:** md-badge exists in @material/web labs; verify status before use. Material Web (`@material/web`) is in maintenance mode; check [web](../web.md) before choosing it for new work.
- **Slint:** M3Badge. Import from `@material` (material-slint); Slint language questions go to the official Slint docs, not this skill. See [slint](../slint.md).

## Do / don't

- Do: Cap counts and clear the badge when the content is seen.
- Don't: Do not badge every destination; it stops meaning anything.

## Checklist

- [ ] Variant chosen by interaction, not silhouette
- [ ] All reachable states implemented or explicitly out of scope
- [ ] Token roles only, no hardcoded colors/sizes copied from defaults
- [ ] Accessible name, state, focus, and target size verified
- [ ] Long localized labels, font scaling/zoom, dark and dynamic color checked
- [ ] Platform symbol and opt-in verified on the resolved version

## Stop conditions

Stop if the count can be stale or duplicated by another indicator.

## Sources

- Material 3 component guidance: https://m3.material.io/components/badges/overview
- Source catalog and freshness rules: [sources](../sources.md)
