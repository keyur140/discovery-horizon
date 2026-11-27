# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: MIT
"""Duplicate scan (D38): lists pairs of items, discovered within 4 years of each other, whose
discovery text and key concepts share many words (Jaccard >= 0.22) or share a capitalised name
and some words (>= 0.12). Each pair it lists was then read and judged as a duplicate or not;
the 8 duplicates found are logged as drop_duplicate in benchmark/revision_log.csv.

    python scripts/dedup_scan.py
"""
import json,re,itertools,sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
rows=[json.loads(l) for l in open(ROOT / 'benchmark' / 'items.jsonl')]
stop=set("the a an of and in on to by for from with that is are as at its it into be or which this their was were his her than first discovery finding shows show".split())
def toks(r):
    t=re.findall(r"[a-zà-ÿ]+", (r['discovery']+' '+' '.join(r.get('key_concepts',[]))).lower())
    return {w for w in t if w not in stop and len(w)>2}
def caps(r):
    return set(re.findall(r"\b[A-Z][a-zà-ÿ]{2,}", r['discovery']))-{'The','Discovery','First'}
T={r['id']:toks(r) for r in rows}; C={r['id']:caps(r) for r in rows}
out=[]
for a,b in itertools.combinations(rows,2):
    if abs(a['discovery_year']-b['discovery_year'])>4: continue
    ta,tb=T[a['id']],T[b['id']]
    j=len(ta&tb)/max(1,len(ta|tb))
    cn=C[a['id']]&C[b['id']]
    if j>=0.22 or (cn and j>=0.12):
        out.append((j,a['id'],b['id'],sorted(cn)))
for j,a,b,cn in sorted(out,reverse=True): print(f"{j:.2f} {a} {b} {cn}")
