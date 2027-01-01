# Android — dependencies and versions

One job: choosing and upgrading Material artifacts safely. Current facts: [version snapshot](version-snapshot.md).

- [MUST: official] Resolve versions from the project's BOM/lockfile first; report resolved artifacts, not requested ones. Dependency upgrades, release-channel changes, and Views→Compose migrations are separate, explicit work — never a side effect of a UI task.
- Compose Material 3, Material3 Adaptive, and Compose UI are separate lines; a BOM maps them, an alpha BOM maps preview lines and is not for production.
- Check toolchain gates before upgrading (Kotlin, compileSdk, AGP minimums move with Compose lines) and the project's own pins, which win over latest.
- Opt-ins are per symbol; grep the resolved API, not release headlines. Alpha symbols get a wrapper + fallback + a removal note.
- Views (Material Components for Android), Wear OS, and Glance use their own artifacts and components; phone Compose APIs are not the default there. See [android views and other surfaces](android-views.md).

Stop: upgrading a dependency to get one component without checking the whole mapping.
