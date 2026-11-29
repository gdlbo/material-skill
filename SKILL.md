---
name: material-design-3
description: Design, implement, review, or upgrade Material 3 and Material 3 Expressive UI. Use for Material You, M3 components and tokens, adaptive layouts, loaders, and screen states on Android, Compose Multiplatform, or the web. Do not apply to non-Material UI unless asked to adopt Material.
---

# Material Design 3

Build for the user's task and the target's conventions. Use Material roles, components, and interaction states; add expression only where it improves hierarchy or feedback.

## Workflow and precision contract

1. **Inspect.** Identify the target, source set and affected hosts, resolved Material libraries, existing theme/navigation, primary task and action, and reachable states. Preserve product identity and architecture unless asked to change them.
2. **Choose.** Define the component variant, adaptive behavior and states. Check the official component guidance and exact installed public API, including opt-ins. Expressive does not inherently require alpha, and a stable artifact can contain experimental symbols. If needed, choose a supported equivalent or explain the tradeoff. Dependency upgrades, release-channel changes, and Views-to-Compose migrations are separate, explicit work.
3. **Implement.** Build hierarchy and layout first; then add semantics, interactions, focus, insets, and state restoration. Keep default tokens and component behavior unless a product or accessibility requirement justifies an override. Do not copy internal defaults into app code.
4. **Verify.** Exercise the affected flows and states at relevant sizes and inputs. Distinguish official design guidance, version-specific library defaults, and this skill's production heuristics.

## Reference router

Pick the platform first, then read only the decision references you need.

| Platform | Read |
| --- | --- |
| Android phone/tablet Compose, Views, Wear OS, Glance widgets | [Android](references/android.md); use the target-specific artifact, not phone Compose APIs by default. |
| Shared Compose UI | [Compose Multiplatform](references/compose-multiplatform.md); verify the source set, resolved JetBrains APIs, and affected hosts. |
| HTML, Material Web, Angular Material, other web frameworks | [Web](references/web.md); don't assume Android Expressive feature parity. |

| Decision | Read |
| --- | --- |
| Hierarchy, containment, color, typography, shape and depth | [Design foundations](references/design-foundations.md) and [style tokens](references/style-tokens.md) |
| Buttons, navigation, inputs, menus, dialogs and sheets | [Component decisions](references/component-specs.md); use the [Android Jetpack Compose](references/implementation-compose.md) or [web](references/implementation-web.md) recipes only when they match the target. Otherwise follow the selected platform reference; verify shared APIs before adapting an Android snippet. |
| Loading, progress, refresh, empty/error and retry | [Loading and screen states](references/components-and-loaders.md) |
| Where and how to use Expressive | [Expressive](references/expressive.md) |
| Windows, foldables, accessibility, keyboard and focus | [Adaptive and accessibility](references/adaptive-accessibility.md) |
| Versions, dependency upgrades or source checks | [Official sources](references/sources.md); refresh version-sensitive facts before changing dependencies. |
| Final UI review | [Anti-patterns](references/anti-patterns.md) |

## Design defaults

- Make the primary action and navigation clear. Group content with alignment, spacing, and typography before adding containers. Avoid nested cards and repeated outlines; use the [containment budget](references/design-foundations.md#containment-budget) as a review heuristic, not a Material requirement.
- Use semantic foreground/background pairs and component defaults. Prefer tonal hierarchy to decorative shadows. Keep functional borders, focus indicators and selection cues; don't strip them for visual restraint or rely on color alone. Use solid themed surfaces by default, not glass, glow, blur, or gradients. Localize any real system/media transparency and provide a readable fallback.
- Use a menu for anchored commands, an exposed dropdown or native equivalent for a field value, a dialog for a short blocking decision, a sheet for a contextual task, and a full screen for complex flows. Keep modal focus, dismissal, and recovery intentional.
- Cover reachable interaction and screen states: pressed, focused, hovered, selected, disabled, loading, refresh, empty, error, offline, and success as applicable. Keep valid content usable during refresh, progress honest, layout stable, and drafts recoverable. Prevent duplicate submission at the state boundary.
- Keep routine workflows calm. Use Expressive shape, type, color, or motion for a primary moment or state change; keep labels and targets stable and retain meaning with motion reduced.

## Verification and handoff

Compilation alone is not visual proof. For implementation work, run the smallest relevant available build, lint, or framework check; for shared changes, compile affected targets where possible. For visible changes, inspect the relevant hosts and window sizes with realistic content; include compact phones and other affected classes for Android phone/tablet, and target-specific cases for Wear, widgets, desktop, and web.

- Check touch targets (48dp on Android), contrast, visible focus, keyboard and assistive technology, long localized labels, font scaling/zoom, dark and dynamic color where applicable, and reduced motion.
- Exercise loading through success/failure, retry, empty and stale-data states as applicable. Verify focus and dismissal for overlays; check insets, IME overlap, scrolling, resize and state continuity where affected.
- Report the resolved libraries and opt-ins, hierarchy and adaptive choices, accessibility and system behavior checked, checks actually run, and hosts/viewports actually observed. Say what remains unverified; do not infer Expressive, accessibility, or visual correctness from a dependency or screenshot alone.
