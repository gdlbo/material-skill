# Verification

One job: proof matched to the claim. Compilation alone is not visual proof.

1. Build/lint: smallest relevant build, lint, or framework check; shared changes compile affected targets.
2. Visual: inspect relevant hosts and window sizes (compact/medium/expanded as applicable) with realistic content — long labels, empty and error states, dark and dynamic color.
3. Interaction: every reachable state exercised (pressed, focused, selected, disabled, loading, empty, error, offline, success); overlays checked for focus and dismissal; insets/IME, scrolling, resize, and state continuity checked where affected.
4. Accessibility: targets, contrast, visible focus, keyboard path, screen-reader names/states on the primary flow, font scaling/zoom, reduced motion. See [accessibility](accessibility.md).
5. Report: resolved libraries and opt-ins, hierarchy/adaptive choices, containment count per region, expressive intensity budget, checks actually run, hosts/viewports actually observed, and what remains unverified. Never infer Expressive, accessibility, or visual correctness from a dependency or a single screenshot.

Stop: claiming verified for a host, size, or input that was not actually run.
