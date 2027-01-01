---
name: material-design-3
description: Design, implement, review, or upgrade Material 3 and Material 3 Expressive UI. Use for Material You, M3 components and tokens, adaptive layouts, loaders, forms, and screen states on Android (Compose/Views/Wear/Glance), Compose Multiplatform, the web, or Slint (material-slint). Do not apply to non-Material UI unless asked to adopt Material.
---

# Material Design 3

Build for the user's task and the target's conventions. Use Material roles, components, and interaction states; add expression only where it improves hierarchy or feedback. Read only the leaves your task needs — each leaf owns one topic, and this file links every leaf directly.

## Priority tags

Rules carry their authority inline: `[MUST: official]`, `[MUST: platform/a11y]`, `[SHOULD: official]`, `[HEURISTIC: skill]` (this skill's production heuristic, not a Material requirement), `[DEFAULT: overridable]`, `[SNAPSHOT: date]` (version fact with a TTL).

Conflict order: user request > MUST platform/accessibility > reality of the installed API > SHOULD official guidance > existing product theme > skill heuristics. State any exception and its reason in the report.

## Preflight gate

Before writing code, fill this in. No filled preflight, no code.

- Target platform/hosts and window size classes; source sets affected
- Resolved Material libraries and versions (from BOM/lockfile, not memory), opt-ins needed
- Existing theme, navigation, and product identity to preserve
- Primary task and primary action; reachable states (loading/empty/error/offline/success)
- Component files read for this task (below); expressive intensity budget per region

Dependency upgrades, release-channel changes, and Views-to-Compose migrations are separate, explicit work.

## Router

Platform: [Android Compose](references/android-compose.md) · [Android dependencies](references/android-dependencies.md) · [Views/Wear/Glance](references/android-views.md) · [Compose Multiplatform](references/compose-multiplatform.md) · [Web](references/web.md) · [Web frameworks](references/web-frameworks.md) · [Slint](references/slint.md)

Foundations: [layout](references/layout.md) · [color](references/color.md) · [typography](references/typography.md) · [shape and containment](references/shape-and-containment.md) · [elevation](references/elevation.md) · [motion](references/motion.md) · [style tokens](references/style-tokens.md) · [expressive](references/expressive.md) · [forms](references/forms.md) · [loading and states](references/loading-and-states.md) · [adaptive layouts](references/adaptive-layouts.md) · [accessibility](references/accessibility.md)

Components (read the exact component's file; disambiguation in [component decisions](references/component-specs.md)): [badge](references/components/badge.md), [bottom-app-bar](references/components/bottom-app-bar.md), [bottom-sheets](references/components/bottom-sheets.md), [button-groups](references/components/button-groups.md), [buttons](references/components/buttons.md), [cards](references/components/cards.md), [carousel](references/components/carousel.md), [checkbox](references/components/checkbox.md), [chips](references/components/chips.md), [date-pickers](references/components/date-pickers.md), [dialogs](references/components/dialogs.md), [divider](references/components/divider.md), [fab](references/components/fab.md), [icon-buttons](references/components/icon-buttons.md), [lists](references/components/lists.md), [loading-and-progress](references/components/loading-and-progress.md), [menus](references/components/menus.md), [navigation-bar](references/components/navigation-bar.md), [navigation-drawer](references/components/navigation-drawer.md), [navigation-rail](references/components/navigation-rail.md), [radio-buttons](references/components/radio-buttons.md), [search](references/components/search.md), [segmented-buttons](references/components/segmented-buttons.md), [side-sheets](references/components/side-sheets.md), [sliders](references/components/sliders.md), [snackbar](references/components/snackbar.md), [split-button](references/components/split-button.md), [switch](references/components/switch.md), [tabs](references/components/tabs.md), [text-fields](references/components/text-fields.md), [time-pickers](references/components/time-pickers.md), [toolbar](references/components/toolbar.md), [tooltips](references/components/tooltips.md), [top-app-bar](references/components/top-app-bar.md)

Process: [verification](references/verification.md) · [anti-patterns](references/anti-patterns.md) · [sources](references/sources.md) · [version snapshot](references/version-snapshot.md)

## Defaults

- Hierarchy first: alignment, spacing, typography before containers. Containment budget per region: [shape and containment](references/shape-and-containment.md).
- Semantic color pairs and component defaults; tonal hierarchy over shadow; no glass/glow/blur/gradient decoration. Solid themed surfaces by default.
- Menu for anchored commands, select for a field value, dialog for a short blocking decision, sheet for a contextual task, full screen for complex flows. Modal focus, dismissal, and recovery are intentional.
- Cover reachable states; keep valid content usable during refresh; progress honest; layout stable; drafts recoverable; no duplicate submission.
- Expressive for primary moments and state changes; routine workflows calm; meaning survives reduced motion.

Forbidden: hardcoded colors/sizes or copied component defaults; placeholder-as-label; color-only state; hover-only actions; version claims from memory; alpha APIs without isolation and fallback; inventing a component/property a library does not have.

## Report template

| Item | Value |
|---|---|
| Resolved libraries + opt-ins | |
| Hierarchy / adaptive choices | |
| Containment count per region | |
| Expressive intensity budget | |
| Accessibility checked (targets, contrast, focus, keyboard, screen reader, scaling, reduced motion) | |
| Checks actually run; hosts/viewports actually observed | |
| Unverified | |
| Exceptions with reason | |

Compilation alone is not visual proof. Full rules: [verification](references/verification.md).
