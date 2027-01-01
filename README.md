# Material Design 3 skill

An agent skill for designing, implementing, and reviewing Material 3 and Material 3 Expressive UI on Android (Jetpack Compose, Views, Wear OS, Glance), Compose Multiplatform, the web, and Slint.

## How it is organized

`SKILL.md` is the entry point and router: priority tags, a preflight gate, and direct links to every reference leaf. Each leaf owns one topic, so an agent reads only what the task needs:

- `references/components/` — one file per Material 3 component (34 components): when to use it, variants, anatomy, states, token roles, accessibility, and how it maps to Compose, web, and Slint ([material-slint](https://github.com/gdlbo/material-slint)).
- Foundations — layout, color, typography, shape and containment, elevation, motion, style tokens, Expressive, forms, loading and screen states, adaptive layouts, accessibility.
- Platforms — Android Compose, Android dependencies, Views/Wear/Glance, Compose Multiplatform, web, web frameworks, Slint.
- Process — verification, anti-patterns, official sources, and a dated version snapshot with a refresh deadline.

Older reference names (`design-foundations.md`, `android.md`, and similar) remain as short routers to the current leaves, so existing links keep working.

## Checking the skill

```sh
python3 scripts/validate_skill.py
```

The validator checks internal links, orphan files, leaf sizes, required component sections, and snapshot freshness. `evals/` holds golden tasks with a scoring rubric for before/after comparisons.

Legacy routers kept for existing links: [design foundations](references/design-foundations.md), [android](references/android.md), [adaptive and accessibility](references/adaptive-accessibility.md), [loading](references/components-and-loaders.md), [Compose implementation](references/implementation-compose.md), [web implementation](references/implementation-web.md).
