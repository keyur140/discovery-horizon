# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: MIT
"""The results page (scripts/build_results.py) on pilot data and on made-up outcomes."""
import csv
import json
import random
import re
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build_results as br  # noqa: E402
from build_site import HYP, verdicts  # noqa: E402

PILOT = ROOT / "runs" / "pilot-all"
TALKIE = "talkie-1930-13b-base"


def visible(html):
    html = re.sub(r"<(style|script)>.*?</\1>", " ", html, flags=re.S)
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html))


def made_up(outcome):
    """The pilot's results.json, changed so that the registered rules give `outcome`."""
    res = json.loads((PILOT / "analysis" / "results.json").read_text())
    res.update(run_id="layout-test", lock={"status": "MATCH"}, excluded_items=[])
    for r in res["H5_hindsight_vs_foresight"].values():
        r["p"] = 0.4 if outcome == "gate" else 0.0          # a p-value of exactly 0 is significant
    for m, r in res["H1_combined_rule"].items():
        r["foresight_supported"] = outcome == "Supported" and m == TALKIE
    res["H1_p_holm"] = {m: 0.01 if outcome == "Inconclusive" else 1.0 for m in res["H1_p_holm"]}
    for r in res["equivalence_tost"].values():
        r["equivalent_to_chance"] = outcome == "Not supported"
    res["horizon"][TALKIE].update(H50=11.6, H50_plo=6.2, H50_phi=float("inf"))
    return res


def write_run(folder, res):
    """A run folder with random answers to the locked number of questions."""
    rng = random.Random(1)
    (folder / "analysis").mkdir(parents=True)
    (folder / "analysis" / "results.json").write_text(json.dumps(res))
    items = [json.loads(line) for line in open(ROOT / "benchmark" / "items.jsonl", encoding="utf-8")][:806]
    with open(folder / "scores.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow("model,family,role,condition,item,field,item_role,lead,correct_pmi".split(","))
        for m, r in {r["model"]: r for r in res["descriptives"]}.items():
            for i in items:
                lead = i["discovery_year"] - r["cutoff"]
                w.writerow([m, r["family"], "ladder" if r["cutoff"] < 2000 else "control_web", "direct", i["id"], i["field"],
                            "foresight" if lead > 0 else "hindsight", lead, int(rng.random() < .3)])
    return folder


def test_pilot_page(tmp_path):
    text = visible(br.build(PILOT, tmp_path / "r.html").read_text(encoding="utf-8"))
    assert "Layout test on pilot data" in text
    assert all(h[0] in text for h in HYP)
    assert not re.search(r"\b(nan|None(?! of)|inf|undefined)\b|[{}]", text)


@pytest.mark.parametrize("outcome", list(br.HEADLINE))
def test_every_outcome_has_its_own_text(tmp_path, outcome):
    res = made_up(outcome)
    say = br.story(res, verdicts(res))
    assert say["key"] == outcome and say["title"] == br.HEADLINE[outcome][0]
    text = visible(br.build(write_run(tmp_path / "run", res), tmp_path / "r.html").read_text(encoding="utf-8"))
    assert "made-up numbers" in text and br.MEANING[outcome][0][2] in text
    assert "Seen coming by the most models" in text and "806 questions" in text
    assert not re.search(r"\b(nan|None(?! of)|inf|undefined)\b|[{}]", text)
    assert ("about 12 years after its cutoff" in text) == (outcome == "Supported")
    assert (br.OPEN in text) == (outcome == "gate")


def test_direction_words():
    res = made_up("Supported")
    for sign, word in ((-1, "cut the odds"), (1, "raised the odds")):
        res["H2_pooled_gee"]["params"]["lead"], res["H2_pooled_gee"]["pvalues"]["lead"] = .02 * sign, 0.0
        res["H3_storieslm_gee"]["params"]["cutoff_c"], res["H3_storieslm_gee"]["pvalues"]["cutoff_c"] = .1 * sign, .001
        say = br.story(res, verdicts(res))
        assert word in say["fade"] and ("better" if sign > 0 else "worse") in say["date"]
    res["H2_pooled_gee"]["pvalues"]["lead"] = None
    assert "no clear fall" in br.story(res, verdicts(res))["fade"]
