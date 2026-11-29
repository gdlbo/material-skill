# Material 3 in Compose Multiplatform

Identify which targets share UI and which only share business logic. Apply this guide to the source sets that own shared Compose UI; use the platform's guide for native screens.

## Dependencies and API availability

- Check the resolved `org.jetbrains.compose.material3:material3` or project alias in the shared source set against the [Compose Multiplatform release mapping](https://github.com/JetBrains/compose-multiplatform/releases). Check Adaptive and navigation separately. An `androidx.compose.*` import does not prove AndroidX/JetBrains API parity, and the Android Compose BOM does not version JetBrains artifacts.
- Verify every needed component and opt-in in the shared source set and on affected targets. Treat the [Jetpack Compose recipes](implementation-compose.md) as Android examples until verified. If an Expressive component is unavailable, preserve the action and semantics with a supported Material 3 variant.

## Shared UI and platform boundaries

- Keep portable theme, state, components and resources in `commonMain` or the project's existing shared UI source set. Keep Android `Context`, system bar APIs and `dynamicLightColorScheme(context)` / `dynamicDarkColorScheme(context)` at the Android host boundary. Supply shared light/dark schemes and inject platform colors only where supported.
- Use supported adaptive APIs or shared size constraints. Let hosts supply posture, safe areas or system integration when the common API cannot. Match Back/Escape, IME and focus to the host instead of emulating Android everywhere.
- Compile the affected targets, not just Android. Inspect resizing, keyboard and pointer on desktop; safe areas, rotation, keyboard and screen readers on mobile; browser behavior if Compose targets the web. Report targets built versus observed. See [compatibility and platform sources](sources.md#compose-multiplatform).
