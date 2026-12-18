#!/usr/bin/env python3
"""Validate the skills in this repository. Run locally or in CI.

Checks:
- Every .claude/skills/<name>/SKILL.md exists with frontmatter
- Frontmatter name matches the folder name; no duplicate skill names
- Description says when to use the skill
- Every skill has Required Inputs, a Quality Check, and an Example
- No placeholder text ([add ...], TODO, Lorem ipsum) in skills/README/CLAUDE
- No secret-like strings (private keys, common token formats) in tracked text
"""
import os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
errors = []

skills_dir = os.path.join(ROOT, ".claude", "skills")
names = {}
if not os.path.isdir(skills_dir):
    errors.append("Missing .claude/skills directory")
else:
    for folder in sorted(os.listdir(skills_dir)):
        path = os.path.join(skills_dir, folder, "SKILL.md")
        if not os.path.isfile(path):
            errors.append(f"{folder}: missing SKILL.md")
            continue
        text = open(path, encoding="utf-8").read()
        m = re.match(r"^---\n(.*?)\n---", text, re.S)
        if not m:
            errors.append(f"{folder}: missing frontmatter")
            continue
        fm = m.group(1)
        name_m = re.search(r"^name:\s*(.+)$", fm, re.M)
        desc_m = re.search(r"^description:\s*(.+)$", fm, re.M)
        if not name_m:
            errors.append(f"{folder}: frontmatter has no name")
        elif name_m.group(1).strip() != folder:
            errors.append(f"{folder}: name '{name_m.group(1).strip()}' does not match folder")
        elif folder in names:
            errors.append(f"Duplicate skill name: {folder}")
        else:
            names[folder] = path
        if not desc_m or "use" not in desc_m.group(1).lower():
            errors.append(f"{folder}: description must say when to use the skill")
        for section in ["## Required Inputs", "Quality Check", "## Example"]:
            if section not in text:
                errors.append(f"{folder}: missing required section '{section}'")

PLACEHOLDERS = ["[add ", "TODO", "Lorem ipsum", "[Business Name]"]
SECRET_PATTERNS = [r"-----BEGIN [A-Z ]*PRIVATE KEY-----", r"ghp_[A-Za-z0-9]{20,}",
                   r"github_pat_[A-Za-z0-9_]{20,}", r"sk-[A-Za-z0-9]{20,}"]
for dirpath, dirnames, filenames in os.walk(ROOT):
    if ".git" in dirpath:
        continue
    for fn in filenames:
        if not fn.endswith((".md", ".csv", ".yml", ".yaml", ".py")):
            continue
        p = os.path.join(dirpath, fn)
        if os.path.abspath(p) == os.path.abspath(__file__):
            continue
        text = open(p, encoding="utf-8", errors="ignore").read()
        rel = os.path.relpath(p, ROOT)
        for ph in PLACEHOLDERS:
            # the keyword template example row is intentional
            if ph in text and not rel.endswith("keyword-mapping-template.csv"):
                errors.append(f"{rel}: placeholder text '{ph}' found")
        for pat in SECRET_PATTERNS:
            if re.search(pat, text):
                errors.append(f"{rel}: secret-like string matching {pat}")

if errors:
    print("VALIDATION FAILED:")
    for e in errors:
        print(" -", e)
    sys.exit(1)
print(f"OK: {len(names)} skills valid ({', '.join(sorted(names))})")
