#!/usr/bin/env python3
"""Validate the skill: links, orphans, leaf size, component sections, snapshot, openai.yaml."""
import pathlib, re, sys, datetime

ROOT = pathlib.Path(__file__).resolve().parent.parent
MAX_LEAF = 10_240
SECTIONS = ["## When to use", "## When not to use", "## Variants", "## Anatomy",
            "## States", "## Token roles", "## Accessibility",
            "## Platform mapping", "## Do / don't", "## Checklist",
            "## Stop conditions", "## Sources"]
errors = []

md_files = sorted(p for p in ROOT.rglob("*.md") if "evals" not in p.parts)
linked = set()
for p in md_files:
    text = p.read_text()
    for target in re.findall(r"\]\(([^)#]+)(?:#[^)]*)?\)", text):
        if target.startswith(("http://", "https://", "mailto:")):
            continue
        dest = (p.parent / target).resolve()
        linked.add(dest)
        if not dest.exists():
            errors.append(f"{p.relative_to(ROOT)}: broken link -> {target}")
    if p.parent.name in ("references", "components") and p.stat().st_size > MAX_LEAF:
        errors.append(f"{p.relative_to(ROOT)}: leaf {p.stat().st_size} B > {MAX_LEAF} B")

for p in md_files:
    if p.name in ("SKILL.md", "README.md"):
        continue
    if p.resolve() not in linked:
        errors.append(f"{p.relative_to(ROOT)}: orphan (not linked from anywhere)")

for p in sorted((ROOT / "references/components").glob("*.md")):
    text = p.read_text()
    for s in SECTIONS:
        if s not in text:
            errors.append(f"{p.relative_to(ROOT)}: missing section {s!r}")

snap = (ROOT / "references/version-snapshot.md").read_text()
# Every dependency line the skill names must carry a fresh version row.
for line in ["Compose BOM", "Compose Material 3", "Compose Material3 Adaptive",
             "Wear Compose Material3", "Glance", "Material Components for Android",
             "Kotlin", "Android Gradle Plugin", "Compose Multiplatform",
             "@material/web", "Angular Material", "MUI", "Vuetify",
             "Slint", "material-slint"]:
    if f"| {line}" not in snap:
        errors.append(f"version-snapshot.md: missing dependency row for {line!r}")
m = re.search(r"\[SNAPSHOT: (\d{4}-\d{2}-\d{2})\]", snap)
if not m:
    errors.append("version-snapshot.md: missing [SNAPSHOT: date] tag")
else:
    checked = datetime.date.fromisoformat(m.group(1))
    age = (datetime.date.today() - checked).days
    if age > 30:
        errors.append(f"version-snapshot.md: snapshot is {age} days old (>30 TTL), refresh it")

# Codex UI metadata: short_description is a 25-64 char picker blurb and
# default_prompt must invoke the skill by its SKILL.md name.
skill_name = re.search(r"^name:\s*(\S+)", (ROOT / "SKILL.md").read_text(), re.M)
openai_yaml = (ROOT / "agents/openai.yaml").read_text()
for field in ["display_name", "short_description", "default_prompt"]:
    if not re.search(rf"^\s+{field}:\s*\"", openai_yaml, re.M):
        errors.append(f"agents/openai.yaml: missing interface.{field}")
short = re.search(r'^\s+short_description:\s*"([^"]*)"', openai_yaml, re.M)
if short and not 25 <= len(short.group(1)) <= 64:
    errors.append(f"agents/openai.yaml: short_description is {len(short.group(1))} chars, want 25-64")
prompt = re.search(r'^\s+default_prompt:\s*"([^"]*)"', openai_yaml, re.M)
if prompt and skill_name and f"${skill_name.group(1)}" not in prompt.group(1):
    errors.append(f"agents/openai.yaml: default_prompt must mention ${skill_name.group(1)}")

if errors:
    print("\n".join(errors))
    print(f"FAIL: {len(errors)} problem(s)")
    sys.exit(1)
print(f"OK: {len(md_files)} markdown files, links/orphans/sizes/sections/snapshot/openai.yaml clean")
