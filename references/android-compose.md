# Android — Jetpack Compose

One job: Compose Material 3 implementation rules. Versions: [version snapshot](version-snapshot.md); dependencies: [android dependencies](android-dependencies.md).

- Theme: MaterialTheme (or MaterialExpressiveTheme where Expressive is chosen) with colorScheme, typography, shapes from one place; dynamic color where the product allows it. Component defaults stay unless overridden in theme.
- Verify the exact symbol and opt-in on the resolved artifact: stable artifacts contain experimental symbols (e.g. LoadingIndicator needs ExperimentalMaterial3ExpressiveApi on Material3 1.5.0). Isolate alpha APIs behind a wrapper with a stable fallback.
- State: hoist state, one owner per piece of state, survive configuration change/process death per platform expectations; side effects out of composition.
- Insets/edge-to-edge: scaffold insets consumed once, IME keeps focused field and submit visible, navigation/status bar contrast handled.
- Adaptive: window size class drives navigation bar/rail/drawer and pane layouts; see [adaptive layouts](adaptive-layouts.md). Material3 Adaptive artifacts are versioned separately — check the mapping.
- Lists/grids: lazy layouts with stable keys; item state does not leak between rows.
- Accessibility: semantics merged where a row is one target, content descriptions for icon actions, 48dp targets. See [accessibility](accessibility.md).

Stop: copying an Android snippet into shared/web code without verifying the target API.
