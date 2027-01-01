# Version snapshot

[SNAPSHOT: 2027-01-02] Checked 2027-01-02 against official release pages. TTL 30 days: after 2027-02-01, refresh before dependency work. This is a dated snapshot, not a pin; project pins win.

| Line | Stable | Date | Notes |
|---|---|---|---|
| Compose Material 3 | 1.5.0 | 2026-11-18 | Expressive APIs in stable artifact; opt-in per symbol (LoadingIndicator still ExperimentalMaterial3ExpressiveApi). 1.6.0-alpha03 preview 2026-12-16 — not production |
| Compose UI / BOM | 1.13.1 / BOM 2026.12.00 | 2026-12-02 | BOM 2026.12.00 maps Material3 1.5.0, Adaptive 1.3.0. Alpha BOM maps preview lines only |
| Compose Material3 Adaptive | 1.3.0 | 2026-08-12 | Versioned separately from Material3 |
| Compose Multiplatform | 1.13.0 | 2026-12-01 | Mapped JetBrains Material3 artifact is not automatically stable/matching AndroidX; check the release mapping |
| @material/web | 2.5.0 | — | Maintenance mode pending new maintainers; README recommends Angular Material. Verify status before new adoption |
| Slint | 1.19.1 | 2026-11-24 | 1.19 line adds editions/project file; check edition and compat features when upgrading |
| material-slint | tracks Slint 1.19.1 | — | Verify pins in its Cargo.toml/README compatibility section |

Rules: resolve from the project first, report resolved artifacts, isolate alpha APIs with fallback, and never quote these numbers after the TTL without rechecking [sources](sources.md).
