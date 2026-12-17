#!/usr/bin/env bash
# Automated repo checks. Run from anywhere: bash tests/check_repo.sh
set -u
cd "$(dirname "$0")/.."
fail=0
note() { echo "FAIL: $*"; fail=1; }

# 1. Required files
for f in skill/SKILL.md skill/scripts/render_pdf.py README.md \
  skill/phases/{00-preflight,01-basics,02-storage,03-baseline-docs,04-fit-interview,05-playbook-prefs,06-job-sites,07-tailoring,08-qa-interview,09-experiences,10-voice,11-mail-cleanup,12-dry-run-and-schedule}.md \
  skill/templates/{playbook,job-sites,tailoring-rules,qa-bank,experiences,voice,application-note,changelog,setup-state}.md \
  skill/interviews/{fit-criteria,application-questions,voice-interview,writing-prompts}.md \
  skill/reference/{ai-tells,hard-rules,adapter-obsidian,adapter-notion,resume-pipeline,scheduled-task-prompts,regions}.md; do
  [ -f "$f" ] || note "missing $f"
done

# 2. SKILL.md front matter
head -1 skill/SKILL.md | grep -q '^---$' || note "SKILL.md has no front matter"
name=$(sed -n 's/^name: *//p' skill/SKILL.md | head -1)
echo "$name" | grep -Eq '^[a-z0-9-]{1,64}$' || note "skill name '$name' is not a valid slug"
echo "$name" | grep -Eqi 'claude|anthropic' && note "skill name must not contain claude or anthropic"

# 3. Every file path mentioned in the skill exists
for ref in $(grep -rhoE '`(phases|templates|interviews|reference|scripts)/[A-Za-z0-9._-]+`' skill | tr -d '`' | sort -u); do
  [ -f "skill/$ref" ] || note "skill refers to $ref, which does not exist"
done

# 4. Every Applications field appears in the Obsidian note template
while IFS= read -r field; do
  grep -q "^$field:" skill/templates/application-note.md || note "application-note.md lacks field '$field'"
done < <(awk '/^## Applications schema/{f=1} f&&/^\| /{print}' skill/phases/02-storage.md | sed -n '3,$p' | cut -d'|' -f2 | sed 's/^ *//;s/ *$//')

# 4b. START.md lists every skill file, and nothing else
listed=$(awk '/^Files:/{f=1;next} f&&/^```$/{n++; if(n==2) exit; next} f&&n==1{print}' skill/START.md | sort)
actual=$(cd skill && find . -type f ! -name START.md ! -path '*/__pycache__/*' | sed 's#^\./##' | sort)
[ "$listed" = "$actual" ] || { note "START.md file list does not match the skill folder"; diff <(echo "$listed") <(echo "$actual"); }

# 5. Render the persona bases
out=$(mktemp -d)
python3 skill/scripts/render_pdf.py tests/persona/resume-base-v1.0.html "$out/html.pdf" --expect-pages 1 || note "HTML render failed"
python3 skill/scripts/render_pdf.py tests/persona/resume-base-v1.0.docx "$out/docx.pdf" || note "docx render failed"
rm -rf "$out"

# 6. Mock forms parse
python3 - <<'PY' || note "a mock form does not parse"
import glob, html.parser
for f in glob.glob("tests/mock-forms/*.html"):
    html.parser.HTMLParser().feed(open(f, encoding="utf-8").read())
PY

# 7. Personal data search (terms file is local and not committed)
if [ -f tests/personal-terms.txt ]; then
  if grep -rniFf tests/personal-terms.txt --exclude=personal-terms.txt --exclude=LICENSE --exclude-dir=.git . ; then
    note "personal terms found in the repo"
  fi
else
  echo "note: tests/personal-terms.txt not present, personal data search skipped"
fi

[ $fail -eq 0 ] && echo "All automated checks passed."
exit $fail
