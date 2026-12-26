# Discovery Horizon
# Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) Independent researcher
# Conducted independently; not an official Brunel University London project.
# SPDX-License-Identifier: MIT
"""One cycle of the confirmatory run `study1` on Kaggle.

    python kaggle/study1/autopilot.py WORK_DIR         look only: check the jobs, write status.json
    python kaggle/study1/autopilot.py WORK_DIR --go    the same, then start the next sessions
                                      [--gpu-hours H]  GPU hours left this week, if Kaggle refuses to say

A cycle asks Kaggle for the state of every unfinished job. The log of an ended session closes
with the session's own record: the cycle checks that the lock is MATCH and that no saved row
was lost, and counts the saved rows. With --go it then starts the job's next session at once:
up to 5 CPU jobs, and one GPU job at a time (decision D43) within the weekly GPU quota. When
every row is in, it starts the last job, z-finish: merge, blind judges, the registered analysis
and the report. A session that saved nothing new is tried once more. After that, or after any
failed check, the job is left alone, listed under "needs attention", and the exit code is 1.

At the end of the cycle, all files of the complete jobs are downloaded and checked line by
line, so that no row is there twice. Kaggle can refuse downloads for days, but not logs: the
run then goes on, and the download is tried again in every cycle. Kaggle can also refuse every
call from a shared internet address. The cycle then stops, says until when, and the next cycle
goes on from there.

It prints row counts only, never an answer or a score, so nobody sees a result before the
run is complete. The same command is used by hand and by .github/workflows/autopilot.yml.
Needs the Kaggle CLI (2.2.5) and KAGGLE_API_TOKEN.
"""
import argparse, glob, json, re, shutil, subprocess, sys, time, urllib.error, urllib.request
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path[:0] = [str(HERE), str(ROOT / "src")]
from make_jobs import JOBS, USER, write  # noqa: E402
from merge_runs import plan  # noqa: E402

STATUS = HERE / "status.json"
LIVE = HERE / "status.live.json"   # the autopilot's last file, fetched from the branch study1-status
LOCK_SHA = "b8912cda2691e975bf037694cd859cca428ecd63bd6792f8afaf1bcf289f9213"
CPU_MAX, GPU_MAX = 5, 1            # Kaggle allows 5 CPU sessions; one GPU job at a time is D43
SESSION_H, MIN_GPU_H = 11.3, 1.5   # hours per session; do not start a GPU job with less quota than this
SAFE_GPU_H = 3.0                   # GPU session length when Kaggle does not say how much quota is left
PAUSE_S = 4                        # seconds between Kaggle calls; bursts of calls get blocked for minutes
MAX_WAIT_S = 180                   # wait this long for Kaggle to answer again; if it asks for more, stop the cycle
LIMITED = 429                      # return code when Kaggle keeps refusing because of its request limit
BLOCKED = [0.0]                    # time until which Kaggle refuses every call from this machine
STEPS = ("finish", "repack-check")
LABEL = {"g0-repack": "talkie repack check (prereg 5.3)", "g1-talkie1930": "talkie-1930 (13B)",
         "g2-tw-base": "TypewriterLM-1913, TimeCapsule, Mr. Chatterbox, modern controls (up to 7B)",
         "g3-talkie-web": "talkie-web, the matched modern control (13B)", "z-finish": "Blind judges + analysis"}


# ---------- Kaggle CLI ----------
def seconds_blocked():
    """How long Kaggle refuses every call from this internet address (0: it answers). Cloud machines
    share their address, so other people's calls count too. This asks without a key."""
    ask = urllib.request.Request("https://api.kaggle.com/v1/kernels.KernelsApiService/GetKernelSessionStatus",
                                 data=b"{}", headers={"Content-Type": "application/json"})
    try:
        urllib.request.urlopen(ask, timeout=30).close()
    except urllib.error.HTTPError as e:
        return int(e.headers.get("retry-after") or 0) if e.code == LIMITED else 0
    except OSError:
        pass
    return 0


def kaggle(*args, tries=3, last=[0.0]):
    """Run one Kaggle CLI command, up to `tries` times if Kaggle refuses because of its request limit.
    If every call is blocked for long, give up at once, also for the other calls of this cycle."""
    text = "429 Too Many Requests"
    for i in range(tries):
        if time.time() < BLOCKED[0]:
            break
        time.sleep(max(0.0, last[0] + PAUSE_S - time.time()))
        r = subprocess.run(["kaggle", *args], capture_output=True, text=True, timeout=900)
        last[0] = time.time()
        text = (r.stdout + r.stderr).strip()
        if "Too Many Requests" not in text and "rate limited" not in text:
            return r.returncode, text
        wait = seconds_blocked()
        if wait > MAX_WAIT_S:
            BLOCKED[0] = time.time() + wait
        elif i < tries - 1:
            time.sleep(max(wait, 45 * (i + 1)))
    return LIMITED, text


def state_of(job):
    """RUNNING, QUEUED, COMPLETE, ERROR, CANCEL..., None when the job was never started, or
    UNKNOWN when Kaggle refuses to say because of its request limit."""
    rc, text = kaggle("kernels", "status", f"{USER}/dh-study1-{job}")
    m = re.search(r"KernelWorkerStatus\.(\w+)", text)
    if m:
        return m.group(1)
    if rc == LIMITED:
        return "UNKNOWN"
    if "Cannot access kernel" in text or "404" in text:
        return None
    raise SystemExit(f"Kaggle did not answer for {job}: {text[:300]}")


def gpu_hours_left(tries=3):
    rc, text = kaggle("quota", "-v", tries=tries)
    m = re.search(r"^GPU,[\d.]+h,([\d.]+)h", text, re.M)
    return float(m.group(1)) if m else None


def push(folder, gpu):
    """Start a session. Returns (started, last line of the CLI's answer)."""
    rc, text = kaggle("kernels", "push", "-p", str(folder), *(["--accelerator", "NvidiaTeslaT4"] if gpu else []))
    return "successfully pushed" in text, text.splitlines()[-1][:200] if text else "no answer"


# ---------- what must be there, and what is there ----------
def expected_rows():
    """Rows each model must save (multiple-choice rows + open answers)."""
    return {m: len(w["rows"]) for m, w in plan().items()}


def check_sessions(sessions):
    """The records that sessions wrote about themselves: problems and finished models."""
    problems = [f"session {s['started_utc']}: lock is not MATCH" for s in sessions
                if s["lock"]["status"] != "MATCH" or s["lock"]["lock_sha256"] != LOCK_SHA]
    finished = {m for s in sessions for m, r in s.get("models", {}).items()
                if isinstance(r, dict) and r.get("rc") == 0}
    if any(s.get("finish_rc") == 0 for s in sessions):
        finished.add("finish")
    return {"problems": problems, "finished": finished, "sessions": sessions}


def read_log(job):
    """Counts and checks from the record at the end of the last session's log, or None if there
    is no such record (the session crashed, or it is from before 22 Dec 2026)."""
    rc, text = kaggle("kernels", "logs", f"{USER}/dh-study1-{job}", "-f")
    try:
        record = json.JSONDecoder().raw_decode(text[text.rindex('\n{\n "') + 1:])[0]
    except ValueError:
        return None
    if record.get("job") != job or "rows_end" not in record:
        return None
    return {"rows": record["rows_end"], **check_sessions([record])}


def read_output(folder, job):
    """Counts and checks from every file in one downloaded job output (no score is read)."""
    rows, twice = {}, []
    for f in sorted(glob.glob(f"{folder}/**/runs/study1/raw/*.jsonl", recursive=True)):
        name = Path(f).name
        if not name.startswith(("mc_", "open_")):
            continue
        model, keys, n = name.split("_", 1)[1][:-6], set(), 0
        for line in open(f, encoding="utf-8"):
            if line.strip():
                try:
                    r = json.loads(line)
                except ValueError:
                    continue            # a line cut off mid-write; the next session removes it
                n += 1
                keys.add((r.get("condition"), r["item"], r.get("sample")))
        if len(keys) != n:
            twice.append(f"{name}: {n - len(keys)} rows saved twice")
        rows[model] = rows.get(model, 0) + len(keys)
    sessions = [json.load(open(f)) for f in glob.glob(f"{folder}/**/runs/study1_sessions/{job}_*.json", recursive=True)]
    got = check_sessions(sorted(sessions, key=lambda s: s["started_utc"]))
    if glob.glob(f"{folder}/**/runs/study1_sessions/talkie_repack_check.json", recursive=True):
        got["finished"].add("repack-check")
    return {**got, "rows": rows, "problems": twice + got["problems"]}


def read_files(folder, job, state):
    """Download and check everything the job has saved, or None while Kaggle refuses downloads."""
    shutil.rmtree(folder, ignore_errors=True)
    folder.mkdir(parents=True)
    # one try only: refusals can last for days, and the next cycle asks again
    rc, text = kaggle("kernels", "output", f"{USER}/dh-study1-{job}", "-p", str(folder), "--page-size", "200", tries=1)
    if rc == LIMITED:
        return None
    got = read_output(folder, job)
    if rc != 0 and not got["sessions"] and state == "COMPLETE":
        why = text.splitlines()[-1][:160] if text else "no answer"
        got["problems"].append(f"output could not be downloaded ({why})")
    return got


def scored_by(job):
    return JOBS[job]["group"]


def models_of(job):
    return scored_by(job) or (["repack-check"] if JOBS[job].get("talkie") else ["finish"])


def last_status():
    """The newest progress file: the one in this checkout or the autopilot's own."""
    found = [json.loads(p.read_text()) for p in (STATUS, LIVE) if p.exists()]
    return max(found, key=lambda s: s.get("updated_utc", ""), default={})


def blocked_note():
    return ("Kaggle refuses every call from this machine" + (
        f" until about {datetime.fromtimestamp(BLOCKED[0], timezone.utc):%H:%M} UTC" if BLOCKED[0] > time.time() else ""))


# ---------- one cycle ----------
def cycle(work, go, gpu_hours=None):
    work = Path(work)
    exp = expected_rows()
    prev = last_status()
    before = {j["job"]: j for j in prev.get("jobs", [])}
    first = state_of("g0-repack")
    if first is None:                   # this job exists, so no answer means no access
        raise SystemExit("Kaggle refused the login: check KAGGLE_API_TOKEN")
    if first == "UNKNOWN":
        print("nothing was checked or started: " + blocked_note())
        return 0

    jobs, attention, started, notes, waiting, quota = [], [], [], [], [], {}
    to_check = []                       # complete jobs whose files are downloaded and checked at the end
    refused = False                     # True once Kaggle has refused a download in this cycle
    # Sessions that run now. A job that ran at the last cycle keeps its slot until its turn below.
    active = {kind: sum(old.get("state") == "Running" and JOBS[job]["gpu"] == (kind == "gpu")
                        for job, old in before.items() if job in JOBS) for kind in ("cpu", "gpu")}

    def start(entry, kind, resume, is_retry):
        """Start the next session of a job. False if no slot is free for it."""
        job, gpu = entry["job"], kind == "gpu"
        if active[kind] >= (GPU_MAX if gpu else CPU_MAX):
            return False
        budget = SESSION_H
        if gpu:
            if not quota:
                hours = gpu_hours_left(3 if gpu_hours is None else 1)
                quota["left"] = gpu_hours if hours is None else hours
            budget = SAFE_GPU_H if quota["left"] is None else min(SESSION_H, quota["left"] - 0.4)
            if budget < MIN_GPU_H:
                notes.append(f"GPU: {quota['left']:.1f} h of the weekly quota left, waiting for the reset")
                active[kind] = GPU_MAX
                return True
        if entry["state"] == "Queued":      # its first session, unless someone else has started it
            state = state_of(job)
            if state is not None:
                active[kind] += 1
                if state != "UNKNOWN":
                    entry["state"] = "Running" if state in ("RUNNING", "QUEUED") else "Resuming"
                return True
        sources = [f"{USER}/dh-study1-{j}" for j in JOBS if j != job] if job == "z-finish" else ()
        folder = write(work / "_jobs", job, resume=resume, extra_sources=sources, budget=budget,
                       min_rows={m: n for m, n in entry["rows"].items() if n})
        ok, answer = push(folder, gpu)
        if ok:
            active[kind] += 1
            entry["state"], entry["retries"] = "Running", entry["retries"] + 1 if is_retry else 0
            started.append(f"{job} ({budget:.1f} h)")
        else:
            notes.append(f"{job}: {answer}")
            if "session count" in answer or "quota" in answer:
                active[kind] = CPU_MAX       # no free slot of this kind now
        return True

    def start_in_order(entry, kind, resume, is_retry):
        """Start this job, but first the jobs before it that still wait for a slot."""
        if go:
            waiting.append((entry, kind, resume, is_retry))
            waiting[:] = [w for w in waiting if w[1] != kind or not start(*w)]

    # Job by job: what is its state, what is saved, and start its next session at once. So each job
    # needs few calls, and a request limit in the middle of a cycle only delays the jobs after it.
    for job, spec in JOBS.items():
        old, models, kind = before.get(job, {}), models_of(job), "gpu" if spec["gpu"] else "cpu"
        entry = {"job": job, "label": LABEL.get(job) or "StoriesLM " + "–".join(dict.fromkeys(m[-4:] for m in (models[0], models[-1]))),
                 "models": models, "models_done": [m for m in models if m in old.get("models_done", [])],
                 "rows": {m: old.get("rows", {}).get(m, 0) for m in scored_by(job)},
                 "rows_expected": {m: exp.get(m, 0) for m in scored_by(job)},
                 "files_checked": old.get("files_checked", old.get("state") == "Done"),
                 "state": "Queued", "retries": old.get("retries", 0), "hw": "2× T4 GPU" if spec["gpu"] else "CPU"}
        jobs.append(entry)
        if len(entry["models_done"]) == len(models):
            entry["state"] = "Done"
            if not entry["files_checked"]:
                to_check.append(entry)
            continue
        if old.get("state", "Queued") == "Queued":      # never started
            if job != "z-finish" or all(j["state"] == "Done" for j in jobs[:-1]):
                start_in_order(entry, kind, False, False)
            continue
        entry["state"] = old["state"]
        active[kind] -= old["state"] == "Running"
        state = state_of(job)
        if state in ("RUNNING", "QUEUED"):
            entry["state"] = "Running"
            active[kind] += 1
            continue
        if state == "UNKNOWN":              # may be running, so its slot stays reserved
            active[kind] += 1
            notes.append(f"{job}: state unknown (Kaggle request limit)")
            continue
        if state is None:
            attention.append(f"{job}: Kaggle does not find this job any more")
            entry["state"] = "Checking"
            continue

        # The last session ended. Its log says what is saved. Without a record in the log, the files say it.
        got, files = read_log(job) if state == "COMPLETE" else None, None
        if got is None:
            got = files = None if refused else read_files(work / job, job, state)
            refused = got is None
        if got is None:
            notes.append(f"{job}: its files are not checked yet (Kaggle refuses downloads for now)")
            if state == "COMPLETE":
                entry["state"] = "Checking"
                continue
            got = {**check_sessions([]), "rows": {}}    # a crashed session: go on from the rows known before
        known = sum(entry["rows"].values())
        lost = {m: (n, got["rows"].get(m, 0)) for m, n in entry["rows"].items() if got["rows"].get(m, 0) < n}
        if got["problems"] or (lost and state == "COMPLETE"):
            attention.append(f"{job}: {'; '.join(got['problems']) or f'saved rows are missing (before, now): {lost}'}")
            entry["state"] = "Checking"
            continue
        if not lost:
            entry["rows"] = {m: got["rows"].get(m, 0) for m in scored_by(job)}
            finished = got["finished"] | set(entry["models_done"])
            entry["models_done"] = [m for m in models if m in finished and entry["rows"].get(m, 0) >= exp.get(m, 0)]
        entry["files_checked"] = files is not None
        if len(entry["models_done"]) == len(models):
            entry["state"], entry["retries"] = "Done", 0
            if files is None:
                to_check.append(entry)
            continue
        entry["state"] = "Resuming"
        last = got["sessions"][-1] if got["sessions"] else {}
        # (sessions started before 22 Dec 2026 do not record rows_start and rows_end)
        progressed = state == "COMPLETE" and bool(last) and (
            "rows_end" not in last or sum(last["rows_end"].values()) > sum(last["rows_start"].values()))
        if state.startswith("CANCEL"):
            attention.append(f"{job}: stopped by hand on Kaggle, so it is not restarted")
            entry["state"] = "Checking"
        elif not progressed and entry["retries"] >= 1:
            attention.append(f"{job}: two sessions in a row saved nothing new (last state {state})")
            entry["state"] = "Failed"
        else:
            start_in_order(entry, kind, bool(got["sessions"]) or known > 0, not progressed)
    for w in waiting:                       # a job after them may have left its slot
        start(*w)

    # Download and check every file of the complete jobs. This comes last: a download is many calls,
    # and after it Kaggle can refuse the calls that restart the other jobs (seen on 26 Dec 2026).
    for entry in to_check:
        job = entry["job"]
        got = None if refused else read_files(work / job, job, "COMPLETE")
        if got is None:
            refused = True
            notes.append(f"{job}: its files are not checked yet (Kaggle refuses downloads for now)")
            continue
        lost = {m: (n, got["rows"].get(m, 0)) for m, n in entry["rows"].items() if got["rows"].get(m, 0) < n}
        if got["problems"] or lost or not got["finished"] >= set(entry["models"]):
            attention.append(f"{job}: {'; '.join(got['problems']) or f'saved rows are missing (log, files): {lost}'}")
            entry["state"] = "Checking"
        entry["files_checked"] = entry["state"] == "Done"

    if BLOCKED[0] > time.time():
        notes.append(blocked_note())
    now = datetime.now(timezone.utc)
    status = {"run_id": "study1", "started": prev.get("started", "2026-12-15T01:15Z"),
              "updated": now.strftime("%d %b %Y, %H:%M UTC"), "updated_utc": now.strftime("%Y-%m-%dT%H:%M:%SZ"),
              "jobs": jobs}
    STATUS.write_text(json.dumps(status, indent=1) + "\n")

    done = sum(len([m for m in j["models_done"] if m not in STEPS]) for j in jobs)
    total = sum(len([m for m in j["models"] if m not in STEPS]) for j in jobs)
    rows, want = (sum(sum(j[k].values()) for j in jobs) for k in ("rows", "rows_expected"))
    print(f"{rows:,} of {want:,} rows saved ({100 * rows / want:.1f}%), {done} of {total} models complete")
    for title, lines in (("running", [j["job"] for j in jobs if j["state"] == "Running"]), ("started now", started),
                         ("notes", notes), ("NEEDS ATTENTION", attention)):
        if lines:
            print(f"{title}: " + "; ".join(lines))
    if done == total:
        print("every row is in; " + ("the report is ready on Kaggle (job z-finish)" if jobs[-1]["state"] == "Done"
                                     else "last step: judges and analysis (job z-finish)"))
    return 1 if attention else 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("work_dir")
    ap.add_argument("--go", action="store_true")
    ap.add_argument("--gpu-hours", type=float)
    a = ap.parse_args()
    sys.exit(cycle(a.work_dir, a.go, a.gpu_hours))
