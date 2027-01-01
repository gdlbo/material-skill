# Official sources

One job: where facts come from. Version facts themselves live in [version snapshot](version-snapshot.md) with a checked date and TTL.

## Design guidance
- Material 3 guidelines and component specs: https://m3.material.io
- Material blog / Expressive updates: https://material.io/blog

## Android
- Compose BOM (latest stable + mapping): https://developer.android.com/develop/ui/compose/bom
- Compose Material 3 release notes and API reference: https://developer.android.com/jetpack/androidx/releases/compose-material3
- AndroidX versions (Material3 Adaptive, Wear Compose, Glance, stable/all channels): https://developer.android.com/jetpack/androidx/versions
- Material Components for Android (Views), maintenance status in its README: https://github.com/material-components/material-components-android
- Kotlin releases: https://kotlinlang.org/docs/releases.html
- Android Gradle Plugin: https://developer.android.com/build/releases/about-agp

## Compose Multiplatform
- JetBrains releases and component mappings: https://github.com/JetBrains/compose-multiplatform/releases
- JetBrains blog release posts: https://blog.jetbrains.com/kotlin/

## Web
- Material Web (@material/web), maintenance-mode status in its README: https://github.com/material-components/material-web
- Angular Material releases: https://github.com/angular/components/releases
- MUI releases: https://github.com/mui/material-ui/releases
- Vuetify (npm, latest + peers): https://www.npmjs.com/package/vuetify

## Slint
- Official Slint documentation: https://docs.slint.dev
- Slint releases: https://github.com/slint-ui/slint/releases
- material-slint component library: https://github.com/gdlbo/material-slint

## Freshness rules

- [SNAPSHOT] Version/status facts are checked against the linked release page before dependency work; the snapshot TTL is 30 days for versions, 90 days for maintenance status.
- Prefer primary sources (release notes, official docs, repository README) over blogs and aggregators; secondary sources are leads, not verification.
- Record the checked date next to every version fact you rely on.
