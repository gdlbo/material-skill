# Official sources

One job: where facts come from. Version facts themselves live in [version snapshot](version-snapshot.md) with a checked date and TTL.

## Design guidance
- Material 3 guidelines and component specs: https://m3.material.io
- Material blog / Expressive updates: https://material.io/blog

## Android
- Compose Material 3 release notes and API reference: https://developer.android.com/jetpack/androidx/releases/compose-material3
- AndroidX versions (stable/all channels): https://developer.android.com/jetpack/androidx/versions/stable-channel
- Material Components for Android (Views): https://github.com/material-components/material-components-android

## Compose Multiplatform
- JetBrains releases and component mappings: https://github.com/JetBrains/compose-multiplatform/releases
- JetBrains blog release posts: https://blog.jetbrains.com/kotlin/

## Web
- Material Web (@material/web), maintenance-mode status in its README: https://github.com/material-components/material-web
- Angular Material: https://material.angular.io

## Slint
- Official Slint documentation: https://docs.slint.dev
- Slint releases: https://github.com/slint-ui/slint/releases
- material-slint component library: https://github.com/gdlbo/material-slint

## Freshness rules

- [SNAPSHOT] Version/status facts are checked against the linked release page before dependency work; the snapshot TTL is 30 days for versions, 90 days for maintenance status.
- Prefer primary sources (release notes, official docs, repository README) over blogs and aggregators; secondary sources are leads, not verification.
- Record the checked date next to every version fact you rely on.
