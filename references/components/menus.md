# Menus

Read this file when the task names or implies this component. Decision rules first, platform mapping last. Token values live in [style tokens](../style-tokens.md); this file names roles only.

## When to use

Anchored list of commands or a value choice from a trigger (overflow, dropdown).

## When not to use

Not for navigation destinations and not for long searchable lists (search/dialog).

## Variants

Dropdown menu, exposed dropdown (field-like), cascading/submenus where supported, Expressive menu shapes.

## Anatomy

Menu surface, items with optional leading icon, trailing shortcut/check, dividers, section labels.

## States

[SHOULD: official] Cover every reachable state, not only the resting one: Open, hovered/focused item, selected item, disabled item, dismissed.

## Token roles

surface-container / on-surface; selected item secondary-container. Use semantic foreground/background pairs; do not hardcode colors. See [color](../color.md) and [style tokens](../style-tokens.md).

## Accessibility

[MUST: platform/a11y] Menu keyboard pattern: arrows, type-ahead, escape returns focus to trigger; items expose role and checked state where applicable. Touch targets are 48dp on Android; visible focus and keyboard operation are required on desktop/web. See [accessibility](../accessibility.md).

## Platform mapping

Verify the exact symbol and opt-in on the resolved library version before writing code; a stable artifact can contain experimental symbols. See [version snapshot](../version-snapshot.md).

- **Compose (Android):** DropdownMenu, DropdownMenuItem, ExposedDropdownMenuBox.
- **Web:** md-menu, md-menu-item, md-sub-menu. Material Web (`@material/web`) is in maintenance mode; check [web](../web.md) before choosing it for new work.
- **Slint:** M3Menu with M3MenuEntry, M3OverflowMenu with M3MenuItem, M3Select for field values. Import from `@material` (material-slint); Slint language questions go to the official Slint docs, not this skill. See [slint](../slint.md).

## Do / don't

- Do: Group related commands with dividers/labels; destructive last and separated.
- Don't: Do not put form controls inside a menu.

## Checklist

- [ ] Variant chosen by interaction, not silhouette
- [ ] All reachable states implemented or explicitly out of scope
- [ ] Token roles only, no hardcoded colors/sizes copied from defaults
- [ ] Accessible name, state, focus, and target size verified
- [ ] Long localized labels, font scaling/zoom, dark and dynamic color checked
- [ ] Platform symbol and opt-in verified on the resolved version

## Stop conditions

Stop if the choice is a form value needing validation — exposed dropdown/select.

## Sources

- Material 3 component guidance: https://m3.material.io/components/menus/overview
- Source catalog and freshness rules: [sources](../sources.md)
