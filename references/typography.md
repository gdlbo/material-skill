# Typography

One job: type roles and text behavior. Scale values live in [style tokens](style-tokens.md).

- [SHOULD: official] Use the 15 roles (display/headline/title/body/label × large/medium/small) by meaning: headline for screen/section titles, title for component headers, body for content, label for actions and meta.
- Hierarchy comes from role + weight + spacing together; do not simulate hierarchy with color alone or with all-caps body text.
- Text survives font scaling to 200%, localization expansion (~30%+), and RTL. Prefer wrapping over truncation for primary content; truncate only meta with an accessible full value.
- Line length stays readable on expanded windows via max content width; see [layout](layout.md).
- Numbers in tables/meta align (tabular figures where the platform offers them); dates, times, and units are locale-formatted, never string-concatenated.
- Expressive type (emphasized weights, variable-font axes) is a hierarchy tool for primary moments, not body text. See [expressive](expressive.md).

Stop: if a label only fits in English at default font size, the layout is not done.
