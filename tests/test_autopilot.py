# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: MIT
"""The Kaggle autopilot (kaggle/study1/autopilot.py) against a simulated Kaggle."""
import json
import re
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "kaggle" / "study1"))
import autopilot  # noqa: E402

ALL_CPU = [j for j, s in autopilot.JOBS.items() if not s["gpu"]]
LOCK = {"status": "MATCH", "lock_sha256": autopilot.LOCK_SHA}


class FakeKaggle:
    """Remembers the state and saved rows of every job and answers like the CLI."""

    def __init__(self, exp):
        self.exp, self.state, self.rows, self.sessions = exp, {"g0-repack": "COMPLETE"}, {}, {}
        self.pushed, self.quota, self.cpu_cap, self.lock = [], 30.0, 5, dict(LOCK)
        self.limited, self.downloads, self.logs, self.tries = False, [], True, []
        self.calls, self.block_after = [], 10 ** 9

    def finish_session(self, job, rows, state="COMPLETE", twice=0):
        """End the running session of `job` with `rows` = {model: total saved rows}."""
        start = dict(self.rows.get(job, {}))
        self.state[job] = state
        if state == "COMPLETE":
            self.rows[job] = {**start, **rows}
            self.sessions.setdefault(job, []).append({
                "job": job, "started_utc": f"2026-12-22T{len(self.sessions.get(job, [])):02d}:00:00Z", "lock": self.lock,
                "models": {m: {"rc": 0 if n >= self.exp[m] else "timeout"} for m, n in self.rows[job].items()},
                "rows_start": start, "rows_end": self.rows[job]})
        self.twice = twice

    def __call__(self, *args, tries=None):
        self.calls.append(args[1])
        if len(self.calls) > self.block_after and args[1] != "push":    # what Kaggle did on 26 Dec 2026
            return autopilot.LIMITED, "429 Client Error: Too Many Requests"
        if args[1] in ("output", "-v"):
            self.tries.append((args[1], tries))
        if args[1] == "output":
            self.downloads.append(args[2].split("dh-study1-")[1])
        if self.limited and args[1] in ("output", "-v"):          # what Kaggle refused on 22-24 Dec 2026
            return autopilot.LIMITED, "429 Client Error: Too Many Requests"
        if args[0] == "quota":
            return 0, f"resource,used,remaining,total,refreshAt\nGPU,1.00h,{self.quota:.2f}h,30.00h,x\nTPU,0.00h,20.00h,20.00h,x"
        if args[1] == "push":
            folder = Path(args[args.index("-p") + 1])
            meta = json.loads((folder / "kernel-metadata.json").read_text())
            job = meta["id"].split("dh-study1-")[1]
            if not meta["enable_gpu"] and sum(self.state.get(j) == "RUNNING" for j in ALL_CPU) >= self.cpu_cap:
                return 0, "Kernel push error: Maximum batch CPU session count of 5 reached."
            code = next(folder.glob("*.py")).read_text()
            assert "@@" not in code
            self.pushed.append((job, bool(meta["kernel_sources"]), float(re.search(r"^BUDGET_H = ([\d.]+)", code, re.M).group(1)),
                                eval(re.search(r"^MIN_ROWS = (\{.*?\})", code, re.M).group(1))))
            self.state[job] = "RUNNING"
            return 0, "Kernel version 1 successfully pushed.  Please check progress at https://example.org"
        job = args[2].split("dh-study1-")[1]
        if args[1] == "status":
            s = self.state.get(job)
            return (0, f'x has status "KernelWorkerStatus.{s}"') if s else (1, f"Cannot access kernel '{job}'")
        if args[1] == "logs":
            last = self.sessions[job][-1] if self.logs and self.state[job] == "COMPLETE" else {}
            return 0, "restored rows\n" + json.dumps(last, indent=1) + "\n[NbConvertApp] Writing 1 bytes"
        if args[1] == "output":
            run = Path(args[args.index("-p") + 1]) / "discovery-horizon" / "runs"
            (run / "study1" / "raw").mkdir(parents=True)
            (run / "study1_sessions").mkdir()
            if self.state[job] == "ERROR":
                return 1, "no output"
            for m, n in self.rows.get(job, {}).items():
                lines = [json.dumps({"condition": "direct", "item": f"i{k}"}) for k in range(n)]
                lines += lines[:self.twice]
                (run / "study1" / "raw" / f"mc_{m}.jsonl").write_text("\n".join(lines) + "\n")
            for i, s in enumerate(self.sessions.get(job, [])):
                (run / "study1_sessions" / f"{job}_{i}.json").write_text(json.dumps(s))
            return 0, "ok"
        raise AssertionError(args)


@pytest.fixture
def world(tmp_path, monkeypatch):
    exp = {m: 10 for job in autopilot.JOBS for m in autopilot.scored_by(job)}
    k = FakeKaggle(exp)
    monkeypatch.setattr(autopilot, "kaggle", k)
    monkeypatch.setattr(autopilot, "expected_rows", lambda: exp)
    monkeypatch.setattr(autopilot, "STATUS", tmp_path / "status.json")
    monkeypatch.setattr(autopilot, "LIVE", tmp_path / "status.live.json")
    monkeypatch.setattr(autopilot.time, "sleep", lambda s: None)
    done = [{"job": "g0-repack", "models": ["repack-check"], "models_done": ["repack-check"], "rows": {}, "state": "Done"}]
    (tmp_path / "status.json").write_text(json.dumps({"started": "2026-12-15T01:15Z", "jobs": done}))
    k.run = lambda go=True: autopilot.cycle(tmp_path / "out", go)
    k.job = lambda job: next(j for j in json.loads((tmp_path / "status.json").read_text())["jobs"] if j["job"] == job)
    return k


def test_expected_rows_total():
    assert sum(autopilot.expected_rows().values()) == 76431


def test_first_cycle_starts_one_gpu_and_five_cpu_jobs(world):
    assert world.run(go=False) == 0 and world.pushed == []
    assert world.run() == 0
    assert [p[0] for p in world.pushed] == ["g1-talkie1930", *ALL_CPU[:5]]
    assert not any(resume for _, resume, _, _ in world.pushed)
    world.run()
    assert len(world.pushed) == 6     # everything is running, so nothing is started twice


def test_resume_then_next_job(world):
    world.run()
    c01 = autopilot.JOBS[ALL_CPU[0]]["group"]
    world.finish_session(ALL_CPU[0], {c01[0]: 10, c01[1]: 4})
    assert world.run() == 0
    assert world.pushed[-1] == (ALL_CPU[0], True, 11.3, {c01[0]: 10, c01[1]: 4})
    assert world.job(ALL_CPU[0])["models_done"] == [c01[0]]
    world.finish_session(ALL_CPU[0], {m: 10 for m in c01})
    assert world.run() == 0
    assert world.job(ALL_CPU[0])["state"] == "Done" and world.pushed[-1][0] == ALL_CPU[5]


def test_no_progress_is_retried_once_only(world):
    world.run()
    world.finish_session("g1-talkie1930", {}, state="ERROR")
    assert world.run() == 0 and world.job("g1-talkie1930")["retries"] == 1
    world.finish_session("g1-talkie1930", {}, state="ERROR")
    n = len(world.pushed)
    assert world.run() == 1 and world.job("g1-talkie1930")["state"] == "Failed"
    assert [p[0] for p in world.pushed[n:]] == ["g2-tw-base"]     # the GPU does not stay idle
    assert world.run() == 1 and len(world.pushed) == n + 1


def test_error_after_progress_keeps_the_known_rows(world):
    world.run()
    m = "talkie-1930-13b-base"
    world.finish_session("g1-talkie1930", {m: 6})
    world.run()
    world.finish_session("g1-talkie1930", {}, state="ERROR")
    assert world.run() == 0
    assert world.pushed[-1] == ("g1-talkie1930", True, 11.3, {m: 6}) and world.job("g1-talkie1930")["rows"] == {m: 6}


@pytest.mark.parametrize("logs", [True, False])
@pytest.mark.parametrize("fault", ["duplicate", "lost", "lock", "cancel"])
def test_failed_checks_stop_the_job(world, fault, logs):
    world.run()
    m = "talkie-1930-13b-base"
    world.finish_session("g1-talkie1930", {m: 6})
    world.run()
    n, world.logs = len(world.pushed), logs
    if fault == "lost":
        world.rows["g1-talkie1930"] = {m: 3}
    if fault == "lock":
        world.lock = {"status": "DEVIATION", "lock_sha256": "x"}
    world.finish_session("g1-talkie1930", {m: {"lost": 3, "duplicate": 10}.get(fault, 8)}, twice=2 * (fault == "duplicate"),
                         state="CANCEL_ACKNOWLEDGED" if fault == "cancel" else "COMPLETE")
    for _ in range(2):
        assert world.run() == 1
        assert "g1-talkie1930" not in [p[0] for p in world.pushed[n:]]
        assert world.job("g1-talkie1930")["state"] == "Checking"


def test_gpu_quota_sets_the_session_length(world):
    world.quota = 6.0
    world.run()
    assert world.pushed[0][:3] == ("g1-talkie1930", False, 5.6)
    world.finish_session("g1-talkie1930", {"talkie-1930-13b-base": 5})
    world.quota = 0.7
    n = len(world.pushed)
    assert world.run() == 0 and len(world.pushed) == n     # waits for the weekly reset


def test_gpu_hours_given_by_hand_count_when_kaggle_is_silent(world):
    world.limited = True
    assert autopilot.cycle(autopilot.STATUS.parent / "out", True, gpu_hours=9.0) == 0
    assert world.pushed[0] == ("g1-talkie1930", False, 8.6, {}) and world.tries == [("-v", 1)]
    world.finish_session("g1-talkie1930", {"talkie-1930-13b-base": 5})
    world.limited, world.quota = False, 5.0                # Kaggle's own answer always wins
    assert autopilot.cycle(autopilot.STATUS.parent / "out", True, gpu_hours=30.0) == 0
    assert world.pushed[-1][:3] == ("g1-talkie1930", True, 4.6)


def test_final_job_starts_when_every_row_is_in(world):
    world.quota = 30.0
    for _ in range(40):
        assert world.run() == 0
        if world.pushed[-1][0] == "z-finish":
            break
        for job, state in list(world.state.items()):
            if state == "RUNNING":
                world.finish_session(job, {m: 10 for m in autopilot.scored_by(job)})
    jobs = [p[0] for p in world.pushed]
    assert jobs[-1] == "z-finish" and sorted(jobs) == sorted(j for j in autopilot.JOBS if j != "g0-repack")
    meta = json.loads((autopilot.STATUS.parent / "out" / "_jobs" / "z-finish" / "kernel-metadata.json").read_text())
    assert len(meta["kernel_sources"]) == len(autopilot.JOBS) - 1     # every job's output is attached
    world.finish_session("z-finish", {})
    world.sessions["z-finish"][-1]["finish_rc"] = 0
    assert world.run() == 0 and world.job("z-finish")["state"] == "Done"
    n = len(world.pushed)
    assert world.run() == 0 and len(world.pushed) == n


def test_files_are_downloaded_once_when_a_job_is_complete(world):
    world.run()
    m = "talkie-1930-13b-base"
    world.finish_session("g1-talkie1930", {m: 4})
    world.run()
    assert world.downloads == []                                # the log is enough to go on
    world.finish_session("g1-talkie1930", {m: 10})
    for _ in range(3):
        assert world.run() == 0
    assert world.downloads == ["g1-talkie1930"] and world.job("g1-talkie1930")["files_checked"]


def test_refused_downloads_do_not_stop_the_run(world):
    world.run()
    m, c01, c02 = "talkie-1930-13b-base", *(autopilot.JOBS[j]["group"] for j in ALL_CPU[:2])
    world.limited = True
    world.finish_session("g1-talkie1930", {m: 4})
    for j, group in zip(ALL_CPU, (c01, c02)):
        world.finish_session(j, {x: 10 for x in group})
    assert world.run() == 0
    assert world.pushed[-3:] == [("g1-talkie1930", True, 3.0, {m: 4}),      # quota unknown: a short GPU session
                                 (ALL_CPU[5], False, 11.3, {}), (ALL_CPU[6], False, 11.3, {})]
    assert world.downloads == [ALL_CPU[0]]                      # one refusal is enough for a cycle
    assert world.tries[-2:] == [("-v", None), ("output", 1)]       # it comes after the restarts, without a second try
    assert world.job(ALL_CPU[1])["state"] == "Done" and not world.job(ALL_CPU[1])["files_checked"]
    n, world.limited = len(world.pushed), False
    assert world.run() == 0 and len(world.pushed) == n          # now the files are checked, nothing is started again
    assert all(world.job(j)["state"] == "Done" and world.job(j)["files_checked"] for j in ALL_CPU[:2])


def test_without_log_and_files_a_job_waits(world):
    world.run()
    m = "talkie-1930-13b-base"
    world.finish_session("g1-talkie1930", {m: 4})
    world.limited, world.logs, n = True, False, len(world.pushed)
    assert world.run() == 0 and [p[0] for p in world.pushed[n:]] == ["g2-tw-base"]
    world.finish_session("g2-tw-base", {}, state="ERROR")       # a crashed session is tried once more all the same
    assert world.run() == 0 and world.pushed[-1][0] == "g2-tw-base"
    world.finish_session("g2-tw-base", {}, state="ERROR")
    world.limited = False
    assert world.run() == 1 and world.pushed[-1] == ("g1-talkie1930", True, 11.3, {m: 4})


def test_newest_progress_file_wins(world):
    world.run()
    newer = json.loads(autopilot.STATUS.read_text())
    newer["updated_utc"] = "2099-01-01T00:00:00Z"
    newer["jobs"][1]["rows"]["talkie-1930-13b-base"] = 7
    autopilot.LIVE.write_text(json.dumps(newer))
    world.run()
    assert world.job("g1-talkie1930")["rows"]["talkie-1930-13b-base"] == 7


def test_no_login_stops(world):
    world.state = {}
    with pytest.raises(SystemExit):
        world.run()


def test_a_blocked_address_changes_nothing(world, capsys):
    world.run()
    world.finish_session("g1-talkie1930", {"talkie-1930-13b-base": 4})
    before, n, world.block_after = autopilot.STATUS.read_text(), len(world.pushed), len(world.calls)
    assert world.run() == 0
    assert len(world.pushed) == n and autopilot.STATUS.read_text() == before
    assert "nothing was checked or started" in capsys.readouterr().out


def test_a_block_in_the_middle_only_delays_the_later_jobs(world):
    world.run()
    m, n = "talkie-1930-13b-base", len(world.pushed)
    world.finish_session("g1-talkie1930", {m: 4})
    for job in ALL_CPU[:5]:
        world.finish_session(job, {x: 3 for x in autopilot.JOBS[job]["group"]})
    world.block_after = len(world.calls) + 8            # login check, then 4 calls for g1 and 3 for the first CPU job
    assert world.run() == 0
    assert [p[0] for p in world.pushed[n:]] == ["g1-talkie1930", ALL_CPU[0]]
    assert world.job(ALL_CPU[1])["state"] == "Running"  # not looked at, so its slot stays reserved
    world.block_after = 10 ** 9
    assert world.run() == 0
    assert [p[0] for p in world.pushed[n + 2:]] == ALL_CPU[1:5]
    assert all(resume for _, resume, _, _ in world.pushed[n:])


def test_a_job_that_someone_else_started_is_not_started_from_scratch(world):
    world.state["g1-talkie1930"] = "RUNNING"
    world.finish_session("g1-talkie1930", {"talkie-1930-13b-base": 4})
    assert world.run() == 0 and "g1-talkie1930" not in [p[0] for p in world.pushed]
    assert world.run() == 0 and world.pushed[-1] == ("g1-talkie1930", True, 11.3, {"talkie-1930-13b-base": 4})


def test_kaggle_is_asked_again_only_as_long_as_it_wants(monkeypatch):
    calls, slept, answer = [], [], ["You have been rate limited.\nretry-after: 59"]
    monkeypatch.setattr(autopilot, "BLOCKED", {"read": 0.0, "start": 0.0})
    monkeypatch.setattr(autopilot, "WAITED", {"read": 0.0, "start": 0.0})
    monkeypatch.setattr(autopilot.time, "sleep", slept.append)
    monkeypatch.setattr(autopilot.subprocess, "run", lambda cmd, **kw: calls.append(cmd) or type("R", (), {
        "returncode": 1, "stdout": "", "stderr": answer[0]})())
    ask = lambda *args, **kw: autopilot.kaggle("kernels", *args, **kw)[0]
    assert ask("output", "x", tries=1) == autopilot.LIMITED and len(calls) == 1
    assert ask("status", "x") == autopilot.LIMITED
    assert len(calls) == 6 and slept.count(60) == 4             # it waited 4 times 60 s, then gave up
    assert ask("logs", "x") == autopilot.LIMITED and len(calls) == 6      # and does not ask again in this cycle
    assert "until about" in autopilot.blocked_note()
    answer[0] = "fine"
    assert ask("push", "x") == 1 and len(calls) == 7            # but sessions can still start
    assert calls[-1][-3:] == ["kernels", "push", "x"]
    compile(autopilot.CLI, "cli", "exec")


def test_jobs_can_start_while_kaggle_shows_nothing(world):
    world.run()
    m = autopilot.JOBS[ALL_CPU[0]]["group"][0]
    for job in ALL_CPU[:5]:
        world.finish_session(job, {x: 10 if job != ALL_CPU[0] else 4 for x in autopilot.JOBS[job]["group"]})
    n, work, world.block_after = len(world.pushed), autopilot.STATUS.parent / "out", len(world.calls)
    assert world.run() == 0 and len(world.pushed) == n          # a normal cycle can do nothing now
    assert autopilot.start_unseen(work, [ALL_CPU[0], *ALL_CPU[5:9]], None) == 0
    assert world.pushed[n] == (ALL_CPU[0], True, 11.3, {m: 1})  # some rows must come back, or the job stops
    assert [p[:2] for p in world.pushed[n + 1:]] == [(j, False) for j in ALL_CPU[5:9]]
    k, world.block_after = len(world.pushed), 10 ** 9
    assert world.run() == 0 and len(world.pushed) == k          # all five slots are taken: nothing starts twice
    assert all(world.job(j)["state"] == "Done" for j in ALL_CPU[1:5])
    with pytest.raises(SystemExit):
        autopilot.start_unseen(work, ["g2-tw-base", "g3-talkie-web"], 30.0)
