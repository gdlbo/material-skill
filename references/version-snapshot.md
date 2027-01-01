# Version snapshot

[SNAPSHOT: 2027-01-02] Checked 2027-01-02 against official release pages and registries (see [sources](sources.md)). TTL 30 days: after 2027-02-01, refresh before dependency work. Latest stable for the top-level line unless marked preview (mapped/transitive artifacts can still be alpha, noted per row); `—` date means no separate release date in the cited source; this is a dated snapshot, not a pin — project pins win.

## Android / Compose

| Line | Stable | Date | Notes |
|---|---|---|---|
| Compose BOM (`androidx.compose:compose-bom`) | 2026.12.00 | 2026-12-02 | Maps core UI/foundation/runtime/animation 1.13.1, Material3 1.5.0, Material3 Adaptive 1.3.0. Alpha/beta BOMs map preview lines only, not production |
| Compose Material 3 | 1.5.0 | 2026-11-18 | Expressive APIs in the stable artifact; opt-in per symbol (LoadingIndicator still ExperimentalMaterial3ExpressiveApi). Preview: 1.6.0-alpha03 (2026-12-16) |
| Compose Material3 Adaptive | 1.3.0 | 2026-08-12 | Versioned separately from Material3; in the stable BOM. Preview: 1.4.0-alpha03 |
| Wear Compose Material3 | 1.7.1 | 2026-10-07 | Own artifacts (`androidx.wear.compose:compose-material3`); do not mix with phone Material3. Preview: 1.8.0-alpha01 |
| Glance (`glance`, `glance-appwidget`, `glance-material3`) | 1.2.0 | 2026-08-26 | Preview: 1.3.0-alpha02 |
| Material Components for Android (Views) | 1.14.0 | 2026-05-13 | Maintenance mode, no planned feature releases; migrate to Compose for new Material work. Requires minSdk 23+ |
| Kotlin (+ Compose compiler plugin, same version) | 2.5.0 | 2026-12-02 | Compose 1.13 line requires Kotlin 2.2+; latest is not mandatory |
| Android Gradle Plugin | 9.5.3 | — | Current stable per official AGP API reference (preview 9.6.0-rc02). Compose 1.13 requires compileSdk 37.1 and the AGP 9 line; a project/IDE pin below latest wins |

## Compose Multiplatform

| Line | Stable | Date | Notes |
|---|---|---|---|
| Compose Multiplatform | 1.13.0 | 2026-12-01 | Mapped `org.jetbrains.compose.material3:material3` is 1.13.0, based on AndroidX Material3 1.5.0; mapped Adaptive is 1.4.0-alpha01 (alpha, based on Adaptive 1.4.0-alpha03) — do not assume it is stable. Android target: compileSdk 37.1, minSdk 24. Preview: 1.14.0-alpha01 |

## Web

| Line | Stable | Date | Notes |
|---|---|---|---|
| @material/web | 2.5.0 | 2026-07-15 | Maintenance mode pending new maintainers; README recommends Angular Material. Verify status before new adoption |
| Angular Material (`@angular/material`) | 22.3.6 | 2026-12-30 | Tracks Angular major; match the project's Angular version |
| MUI (`@mui/material`) | 9.6.0 | 2026-11-23 | Own token/theme system; verify M3 vs M2 styling per version. Preview: 10.0.0-alpha.0 |
| Vuetify | 4.4.3 | 2026-12-30 | Vue 3 peer (`^3.5.0 \|\| ^3.6.0-0`); verify component coverage |

## Slint

| Line | Stable | Date | Notes |
|---|---|---|---|
| Slint | 1.19.1 | 2026-11-24 | 1.19 line adds editions/project file; check edition and compat features when upgrading |
| material-slint | tracks Slint 1.19.1 | — | Git dependency, no separate release line; verify pins in its Cargo.toml/README compatibility section |

Rules: resolve from the project first, report resolved artifacts with their coordinate and source (lockfile, dependency report, registry, or official release page), isolate alpha APIs with fallback, and never quote these numbers after the TTL without rechecking [sources](sources.md).
