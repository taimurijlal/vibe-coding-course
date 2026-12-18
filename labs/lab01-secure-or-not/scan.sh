#!/usr/bin/env bash
# Scan an AI-generated app with Semgrep (code) and gitleaks (secrets).
# Usage: bash scan.sh <app-folder>
set -uo pipefail
APP="${1:-my-app}"
OUT="$(dirname "$0")/results"
mkdir -p "$OUT"
[ -d "$APP" ] || { echo "Folder '$APP' not found"; exit 1; }

echo "== Semgrep (OWASP Top 10 + Python + Flask rules) =="
semgrep scan --quiet --no-git-ignore --config p/owasp-top-ten --config p/python --config p/flask \
  --json --output "$OUT/semgrep.json" "$APP" >/dev/null 2>&1
python3 - "$OUT/semgrep.json" <<'PY'
import json, sys, collections
d = json.load(open(sys.argv[1]))
sev = collections.Counter(r["extra"]["severity"] for r in d.get("results", []))
print(f"  findings: {len(d.get('results', []))}  " + "  ".join(f"{k}: {v}" for k, v in sorted(sev.items())))
for r in d.get("results", [])[:15]:
    print(f"  - {r['path']}:{r['start']['line']}  {r['check_id'].split('.')[-1]}")
PY

echo
echo "== gitleaks (hardcoded secrets) =="
gitleaks dir "$APP" --no-banner --report-format json --report-path "$OUT/gitleaks.json" >/dev/null 2>&1
python3 -c "import json;d=json.load(open('$OUT/gitleaks.json'));print(f'  secrets found: {len(d)}');[print(f\"  - {x['File']}:{x['StartLine']}  {x['RuleID']}\") for x in d[:10]]"

echo
echo "Full results saved in $OUT/. Add your numbers to the class sheet."
