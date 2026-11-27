#!/usr/bin/env python3
# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: MIT
"""Build the two PDFs from the Markdown documents (optional; needs pandoc and Node
with Playwright's Chromium). Every number in the PDFs comes from the documents and
run reports in this folder; nothing is typed in by hand here.

    PYTHONPATH=src python scripts/build_pdfs.py   ->  dist/*.pdf
"""
from __future__ import annotations

import datetime as dt
import html
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from dh import __version__  # noqa: E402
from dh.authorship import AUTHOR  # noqa: E402
from dh.hashing import sha256_file  # noqa: E402

DIST = ROOT / "dist"
AI = ("This project was built with help from Claude (Anthropic), an AI assistant, used through Claude Code. "
      "Claude wrote most of the code, drafted the benchmark questions, the preregistration and the "
      "documentation, and ran the checks and tests. KEYUR SHAILESHKUMAR PATEL made every research decision "
      "(marked as the author's decision in the preregistration), approved the automated audit of the questions "
      "(D41; the author did not read the items one by one), and takes full "
      "responsibility for the work. Claude is a tool, not an author.")
BLOCK = re.compile(r"^(\*\*Author:\*\*|\*\*Affiliations:\*\*|\*Conducted independently|\*\*AI-use statement\.\*\*).*$", re.M)


def md(path: Path, keep_block=False, shift=0) -> str:
    t = path.read_text(encoding="utf-8")
    if not keep_block:
        t = BLOCK.sub("", t)
    # images: make paths absolute so one combined file can find them
    t = re.sub(r"!\[([^\]]*)\]\(([^)]+)\)",
               lambda m: f"![{m.group(1)}]({(path.parent / m.group(2)).resolve().as_posix()})", t)
    if shift:
        t = re.sub(r"^(#+) ", lambda m: "#" * (len(m.group(1)) + shift) + " ", t, flags=re.M)
    return t.strip() + "\n\n"


def cover(title, subtitle, contents) -> str:
    a = AUTHOR
    li = "".join(f"<li>{html.escape(c)}</li>" for c in contents)
    return f"""<section class="cover">
<p class="kicker">Discovery Horizon · version {__version__} · {dt.date.today():%d %B %Y}</p>
<h1 class="title">{html.escape(title)}</h1>
<p class="subtitle">{html.escape(subtitle)}</p>
<div class="author"><p><strong>{a['name']}</strong><br>ORCID <a href="{a['orcid']}">{a['orcid']}</a></p>
<p>(1) {a['affiliations'][0]}<br>(2) {a['affiliations'][1]}</p>
<p><em>{a['note']}</em></p></div>
<div class="ai"><strong>AI-use statement.</strong> {AI}</div>
<div class="contents"><p><strong>In this document</strong></p><ol>{li}</ol></div>
<p class="licence">Code: MIT. Benchmark and documents: CC BY 4.0.</p>
</section>
"""


def build(name, title, subtitle, parts, extra_md="", contents=None):
    DIST.mkdir(exist_ok=True)
    body = "".join(p for _, p in parts) + extra_md
    src = DIST / f"{name}.md"
    src.write_text(body, encoding="utf-8")
    head = DIST / f"{name}.cover.html"
    head.write_text(cover(title, subtitle, contents or [t for t, _ in parts]), encoding="utf-8")
    out_html = DIST / f"{name}.html"
    subprocess.run(["pandoc", str(src), "-f", "gfm+tex_math_dollars", "-t", "html5", "--standalone",
                    "--embed-resources", "--css", str(ROOT / "scripts" / "pdf" / "style.css"),
                    "--metadata", f"title={title}", "--include-before-body", str(head),
                    "-o", str(out_html)], check=True)
    pdf = DIST / f"{name}.pdf"
    subprocess.run(["node", str(ROOT / "scripts" / "pdf" / "print.js"), str(out_html), str(pdf),
                    f"{AUTHOR['name']} · {title}"], check=True)
    for f in (src, head):
        f.unlink()
    return pdf


def main():
    D, B = ROOT / "docs", ROOT / "benchmark"
    worlds = sorted((ROOT / "runs" / "worlds").glob("W*/analysis/report.md"))
    sim = ROOT / "runs" / "simulation" / "analysis" / "report.md"
    dossier = [
        ("Project brief (plain language and technical)", md(D / "PROJECT_BRIEF.md")),
        ("Exploratory validation: results of the dress rehearsal", md(D / "EXPLORATORY_VALIDATION.md")),
        ("Real-model results: the merged pilot", md(D / "PILOT_RESULTS.md")),
        ("Safeguards learned from earlier projects", md(D / "SAFEGUARDS.md")),
        ("Before registering: the final checklist", md(D / "REGISTRATION_CHECKLIST.md")),
        ("Preregistration (draft v0.5)", md(ROOT / "prereg" / "PREREGISTRATION.md")),
        ("Decisions log", md(D / "DECISIONS.md")),
        ("Issues log", md(D / "ISSUES.md")),
        ("Deviations log", md(D / "DEVIATIONS.md")),
        ("Data card", md(B / "DATACARD.md")),
        ("Item authoring rules", md(B / "AUTHORING.md")),
        ("Impact", md(D / "IMPACT.md")),
        ("Feasibility", md(D / "FEASIBILITY.md")),
        ("README: how to run it", md(ROOT / "README.md")),
    ]
    app = []
    if sim.exists():
        app.append(("Appendix A. Full run report: planted-horizon simulation", "# Appendix A. Full run report: planted-horizon simulation\n\n"
                    "Simulated items and simulated models; reproduced by `python -m dh simulate`.\n\n" + md(sim, shift=1)))
    pilot = ROOT / "runs" / "pilot-all" / "analysis" / "report.md"
    if pilot.exists():
        app.append(("Appendix P. Full run report: merged pilot on the practice items",
                    "# Appendix P. Full run report: merged pilot on the practice items\n\n"
                    "Real models, practice items only, exploratory; see PILOT_RESULTS.md for the reading.\n\n"
                    + md(pilot, shift=1)))
    for i, w in enumerate(worlds):
        nm = w.parents[1].name
        app.append((f"Appendix {chr(66 + i)}. Full run report: world {nm}",
                    f"# Appendix {chr(66 + i)}. Full run report: world {nm}\n\n"
                    "Synthetic models on the real 500 items; reproduced by `python scripts/validate_worlds.py`.\n\n"
                    + md(w, shift=1)))
    files = ["prereg/PREREGISTRATION.md", "benchmark/items.jsonl", "benchmark/split.json",
             "benchmark/temporal_probes.jsonl", "benchmark/cue_baselines.json",
             "docs/validation/validation_results.json", "runs/pilot-all/analysis/report.md",
             "runs/pilot-all/PILOT_SUMMARY.md", "runs/pilot-cpu/analysis/report.md",
             "benchmark/revision_log.csv", "benchmark/audit_log.csv", "benchmark/AUDIT_RULE_v1.md"] + [str(w.relative_to(ROOT)) for w in worlds]
    integ = "# Integrity: SHA-256 of the key files\n\nCheck any of them with `sha256sum <file>`.\n\n| File | SHA-256 |\n|---|---|\n" + "".join(
        f"| `{f}` | `{sha256_file(ROOT / f)}` |\n" for f in files if (ROOT / f).exists())
    p1 = build("Discovery_Horizon_Full_Dossier", "The Discovery Horizon: full dossier",
               "Every document and every result of version " + __version__ + " in one file",
               dossier + app, "\n\n" + integ)
    p2 = build("Discovery_Horizon_Project_Brief", "The Discovery Horizon: project brief",
               "How far ahead can a time-frozen language model see? With a plain-language part for every reader",
               [("Project brief", md(D / "PROJECT_BRIEF.md"))],
               contents=re.findall(r"^## (Part .*)$", (D / "PROJECT_BRIEF.md").read_text(), re.M))
    for p in (p1, p2):
        print(p, sha256_file(p))


if __name__ == "__main__":
    main()
