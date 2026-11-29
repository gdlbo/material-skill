# Material Design 3 Skill

An agent skill for designing, implementing, and reviewing Material 3 (M3) and Material 3 Expressive (M3E) UI. It covers Jetpack Compose, Android Views, Wear OS, Glance widgets, Compose Multiplatform, and the web.

It helps agents choose the right component, build hierarchy with semantic tokens, and verify real flows—including loading, empty, error, and recovery states. It favors platform defaults and readable, solid surfaces over nested cards, decorative borders, and glass effects.

## Install

Install from GitHub with the npm-distributed [Skills CLI](https://github.com/vercel-labs/skills):

```shell
npx skills add gdlbo/material-skill
```

For a non-interactive, user-level Codex install and subsequent updates:

```shell
npx skills add gdlbo/material-skill --skill material-design-3 --agent codex --global --yes
npx skills update material-design-3 --global --yes
```

The install from GitHub uses the published repository, not a local working tree. To preview which skill the CLI discovers in a local checkout, run `npx skills add . --list` from the repository root.

## Use

Describe the task, platform, constraints, and what to verify:

```text
Use $material-design-3 to implement filters in this Compose list. Reuse the existing theme and dependencies. Check the dropdown and sheet on compact and expanded windows, including focus, dismissal, refresh, and retry.
```

```text
Use $material-design-3 to audit this web form. Check component roles, keyboard focus, zoom, and pending and error states. Report what you tested and what remains unverified.
```

## What the skill covers

| Decision | Start here |
| --- | --- |
| Task workflow and platform routing | [SKILL.md](SKILL.md) |
| Hierarchy, shape, color, typography, and elevation | [Design foundations](references/design-foundations.md), [style tokens](references/style-tokens.md), [Expressive](references/expressive.md) |
| Buttons, navigation, forms, dropdowns, dialogs, and sheets | [Component decisions](references/component-specs.md), [Compose recipes](references/implementation-compose.md), [web recipes](references/implementation-web.md) |
| Loading, progress, refresh, empty/error, and retry | [Loading and screen states](references/components-and-loaders.md): use real progress when measurable, skeletons only for predictable layouts, and keep valid content visible on refresh. |
| Resizing, foldables, keyboard, and accessibility | [Adaptive layout and accessibility](references/adaptive-accessibility.md) |
| What to avoid and what to check before shipping | [Anti-patterns](references/anti-patterns.md) |

## Platform and version policy

| Platform | Guidance |
| --- | --- |
| Android phone and tablet | [Android](references/android.md). Stable Compose Material 3 `1.5.0` includes Expressive APIs; check opt-ins per symbol. Android Views/MDC is maintained separately and is in maintenance mode. |
| Wear and widgets | [Wear and Glance](references/android.md#other-android-surfaces). Each has its own APIs and constraints. |
| Shared Compose UI | [Compose Multiplatform](references/compose-multiplatform.md). Check the JetBrains artifacts and affected hosts; the Android BOM does not version shared dependencies. |
| Web | [Web](references/web.md). Angular Material supports M3 theming; Material Web is in maintenance mode. Do not assume Android Expressive parity. |

This repository is a skill and reference set, not an app dependency manifest. Before upgrading a consuming app, verify its resolved dependencies, toolchain requirements, and exact APIs against [official sources and the dated release snapshot](references/sources.md). Refresh version claims from primary sources and label design guidance, versioned defaults, and local heuristics separately when maintaining these docs.
