# Search

Read this file when the task names or implies this component. Decision rules first, platform mapping last. Token values live in [style tokens](../style-tokens.md); this file names roles only.

## When to use

Finding content by query: search bar entry point and full search view with suggestions/results.

## When not to use

Not as a generic text field and not for filtering a short visible list (chips).

## Variants

Search bar (docked), search view (full-screen), Expressive variants.

## Anatomy

Leading search icon, input, trailing clear/avatar/actions, suggestions list.

## States

[SHOULD: official] Cover every reachable state, not only the resting one: Inactive, active/typing, suggestions, results, empty, error/offline.

## Token roles

surface-container-high / on-surface; hint on-surface-variant. Use semantic foreground/background pairs; do not hardcode colors. See [color](../color.md) and [style tokens](../style-tokens.md).

## Accessibility

[MUST: platform/a11y] Input labeled 'Search <scope>'; suggestions are listbox options; results count announced; clear action labeled. Touch targets are 48dp on Android; visible focus and keyboard operation are required on desktop/web. See [accessibility](../accessibility.md).

## Platform mapping

Verify the exact symbol and opt-in on the resolved library version before writing code; a stable artifact can contain experimental symbols. See [version snapshot](../version-snapshot.md).

- **Compose (Android):** SearchBar, DockedSearchBar with SearchBarState.
- **Web:** No stable @material/web search; token-build or framework. Material Web (`@material/web`) is in maintenance mode; check [web](../web.md) before choosing it for new work.
- **Slint:** M3SearchBar, M3SearchView. Import from `@material` (material-slint); Slint language questions go to the official Slint docs, not this skill. See [slint](../slint.md).

## Do / don't

- Do: Keep recent/suggested queries useful and removable; preserve query on back.
- Don't: Do not submit on every keystroke without debounce/cancellation.

## Checklist

- [ ] Variant chosen by interaction, not silhouette
- [ ] All reachable states implemented or explicitly out of scope
- [ ] Token roles only, no hardcoded colors/sizes copied from defaults
- [ ] Accessible name, state, focus, and target size verified
- [ ] Long localized labels, font scaling/zoom, dark and dynamic color checked
- [ ] Platform symbol and opt-in verified on the resolved version

## Stop conditions

Stop if there is nothing searchable — do not add decorative search.

## Sources

- Material 3 component guidance: https://m3.material.io/components/search/overview
- Source catalog and freshness rules: [sources](../sources.md)
