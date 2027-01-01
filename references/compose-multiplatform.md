# Compose Multiplatform

One job: shared Compose UI without Android assumptions. Versions: [version snapshot](version-snapshot.md).

- A stable Compose Multiplatform release does not imply every mapped artifact is stable or matches AndroidX; check the JetBrains component mapping for the exact release. In 1.13.0 the mapped Material3 is stable (based on AndroidX 1.5.0) but mapped Adaptive is still alpha.
- Verify source set for every API: common, androidMain, desktop, iOS, web (Wasm/JS stability differs per target). Platform actuals stay thin; shared UI does not import Android-only symbols.
- Theme, navigation, insets, IME, focus, and accessibility semantics differ per host; test affected hosts, not only Android. Desktop needs hover, keyboard, window resize; iOS needs safe areas and native text input behavior; web needs focus/zoom.
- Adaptive layout by window size on every host; see [adaptive layouts](adaptive-layouts.md). Do not key layout to platform name.
- Resources, fonts, and icons: multiplatform resource APIs; Material Symbols availability checked per target.
- Report which hosts were actually compiled and observed; see [verification](verification.md).

Stop: adapting an Android snippet into common code without verifying the shared API exists.
