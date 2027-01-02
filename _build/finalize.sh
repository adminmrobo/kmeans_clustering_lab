#!/bin/bash
# 빌드 → 지식 색인 조립 → 점검 (작업 환경 경로 기준)
set -e
cd "$(dirname "$0")"
RS=/root/.claude/skills/synced/5c4cdcbd-c458-458b-abad-45cd67676395_f15a0a16-6ee9-44d8-9ec7-5b168737f051/ai-lab-retrofit
python3 gen_kg.py >/dev/null
python3 build.py src/index.html ../index.html >/dev/null
python3 build.py src/practice.html ../practice/index.html >/dev/null
for p in 01:01_kmeans 02:02_choose_k 03:03_other_methods; do s=${p%%:*}; o=${p##*:}
  python3 build.py src/$s.html ../$o.html >/dev/null
  python3 $RS/tools/retrofit.py ../$o.html --kg kg/$o/kg.json --refs kg/$o/refs.json --meta kg/$o/meta.json --backbone $RS/data/backbone_ai.json -o ../$o.kg.html >/dev/null
  python3 $RS/tools/check.py ../$o.html ../$o.kg.html --backbone $RS/data/backbone_ai.json --registry $RS/data/KG_00_registry.json --report kg/$o/check_report.md >/dev/null
  python3 - ../$o.kg.html <<'PY'
import sys
p=sys.argv[1]; s=open(p).read()
import re
s=re.sub(r"/\* 내려받기: claude\.ai 아티팩트 안에서는.*?\nfunction anchorSave\(blob,name\)\{", "/* 내려받기: 브라우저의 일반 내려받기 */\nfunction anchorSave(blob,name){", s, flags=re.S)
s=re.sub(r"function download\(blob,name\)\{\n  return DLP\.then.*?\n  \}\);\n\}", "function download(blob,name){anchorSave(blob,name); return Promise.resolve();}", s, flags=re.S)
s=s.replace("'<div class=\"files\"></div><p class=\"note\">claude.ai 화면에서 개별 파일을 받으면 .bib·.ris·.ttl·.jsonld 이름 끝에 .txt가 붙는다(끝의 .txt만 지우면 원래 형식). ZIP 안의 파일은 원래 이름 그대로다.</p>'+","'<div class=\"files\"></div>'+")
for a,b in [('사다리 경로','개념 순서 경로'),('사다리 사슬','개념 순서 사슬'),('// 칸 수 계산','// 항목 수 계산'),('(빈칸으로 둠)','(공란으로 둠)'),('loc 칸이','loc 항목이')]: s=s.replace(a,b)
open(p,'w').write(s)
PY
  mv ../$o.kg.html ../$o.html; grep -A0 '^## 오류' kg/$o/check_report.md
done
echo built
