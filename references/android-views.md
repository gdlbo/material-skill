# Android — Views, Wear OS, Glance

One job: non-Compose Android surfaces. Versions: [version snapshot](version-snapshot.md).

- Views: Material Components for Android (MDC-Android) themes/components; it is in maintenance mode with no planned feature releases, so new Material work goes to Compose and Views work is maintenance or migration. Do not mix Compose Material3 assumptions into Views screens. Migration to Compose is explicit, separate work.
- Wear OS: Wear Compose Material3 has its own components (curved layouts, time text, rotary input); phone components do not transfer. Targets and typography follow watch constraints.
- Glance widgets: Glance app-widget components and state; no interactive Material components beyond what Glance supports; design for sizes and update cadence.
- Each surface: verify the target-specific artifact, resolved version, and component availability in [sources](sources.md) before designing.

Stop: designing a Wear/Glance screen from phone component files.
