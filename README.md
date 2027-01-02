# Material Design 3 skill

An agent skill for designing, implementing, and reviewing Material 3 and Material 3 Expressive UI on Android (Jetpack Compose, Views, Wear OS, Glance), Compose Multiplatform, the web, and Slint.

## Install

Install from GitHub with the [Skills CLI](https://github.com/vercel-labs/skills). Use whichever package runner you already have; all of them fetch the same `skills` package and take the same flags. The CLI requires Node.js 22.20 or later:

```shell
# npm
npx skills add gdlbo/material-skill
# Bun
bunx skills add gdlbo/material-skill
# pnpm
pnpm dlx skills add gdlbo/material-skill
# Yarn 2+ (Berry; Yarn Classic has no dlx, use npx)
yarn dlx skills add gdlbo/material-skill
```

The CLI asks which agents to install for and installs into the current project by default; add `--global` for a user-level install. For a non-interactive, user-level Codex install and subsequent updates (swap `npx` for `bunx`, `pnpm dlx`, or `yarn dlx` if you prefer):

```shell
npx skills add gdlbo/material-skill --skill material-design-3 --agent codex --global --yes
npx skills update material-design-3 --global --yes
```

Without the CLI, clone the repository straight into your agent's skills directory and update it with `git pull` there:

```shell
git clone https://github.com/gdlbo/material-skill ~/.agents/skills/material-design-3
```

That path covers Codex and the other agents sharing `~/.agents/skills/`; use `.agents/skills/material-design-3` inside a project for a project-level install, or `~/.claude/skills/material-design-3` for Claude Code.

The install from GitHub uses the published repository, not a local working tree. To preview which skill the CLI discovers in a local checkout, run `npx skills add . --list` from the repository root.

## Use

Describe the task, platform, constraints, and what to verify:

```text
Use $material-design-3 to implement filters in this Compose list. Reuse the existing theme and dependencies. Check the dropdown and sheet on compact and expanded windows, including focus, dismissal, refresh, and retry.
```

```text
Use $material-design-3 to audit this web form. Check component roles, keyboard focus, zoom, and pending and error states. Report what you tested and what remains unverified.
```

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

The validator checks internal links, orphan files, leaf sizes, required component sections, snapshot freshness, and the Codex UI metadata in `agents/openai.yaml`. `evals/` holds golden tasks with a scoring rubric for before/after comparisons.

Legacy routers kept for existing links: [design foundations](references/design-foundations.md), [android](references/android.md), [adaptive and accessibility](references/adaptive-accessibility.md), [loading](references/components-and-loaders.md), [Compose implementation](references/implementation-compose.md), [web implementation](references/implementation-web.md).
