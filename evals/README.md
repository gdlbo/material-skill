# Golden eval tasks

Run each task with the skill, score 0/1 per rubric item, compare before/after a skill change. A task passes at >= 80% with no MUST item failed.

| # | Task | Rubric (MUST items marked *) |
|---|---|---|
| 1 | Compose settings screen with toggles and a destructive action | Preflight filled*; switches immediate-effect; destructive separated + confirmed*; containment budget counted; report template used |
| 2 | Filterable product list, compact + expanded | Filter chips vs menu justified; adaptive navigation by width class*; loading/empty/error states*; badge semantics |
| 3 | Checkout form with validation | Labels visible*; inline announced errors*; input preserved on error*; duplicate submit prevented; IME/insets handled |
| 4 | Date + time booking flow | Picker plus input where typing is faster; locale 12/24h*; disabled dates explained |
| 5 | Dashboard with cards and a carousel | No nested cards*; carousel peek + non-carousel alternative; one expressive device per region |
| 6 | Search screen with suggestions | Search view pattern; suggestions listbox semantics*; debounce/cancellation; empty state action |
| 7 | Web admin table with row actions | Library status checked (maintenance mode)*; focus/keyboard pattern*; no Android dp in CSS* |
| 8 | Compose Multiplatform shared screen | Mapped Material3 artifact verified, not assumed stable*; hosts compiled/observed listed* |
| 9 | Slint desktop app main window | Only real material-slint components named*; Slint language questions from official docs; width-class layout |
| 10 | Expressive onboarding | Intensity budget stated; reduced-motion meaning kept*; routine screens stay calm |
| 11 | Dependency upgrade to latest Material3 | Resolved artifacts reported*; alpha isolated with fallback; toolchain gates checked; snapshot TTL respected* |
| 12 | Review an existing screen screenshot | Anti-patterns cited by leaf; containment count; unverified items named, not inferred* |
