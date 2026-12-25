#!/usr/bin/env python3
"""AI WORKS ジョブ管理（無人運用の土台）。

  start  --job J   状態読込・ロック取得・停止判定・AI作業の表示（実行開始時に必ず呼ぶ）
  run    --job J   定型処理（ステップ）を実行。ステップごとにリトライ、途中再開、結果を記録
  finish --job J   RUN_LOG 追記・STATE/PROGRESS 更新・git commit/push・バックアップ・ロック解放
  status           現在の状態を表示
  all    --job J   start→run→finish を一括（AI作業なしの定型ジョブ用。GitHub Actions 等から）

障害対応: 重複実行防止（ロック）、ステップ単位のリトライ（指数バックオフ）、途中再開（チェックポイント）、
連続失敗で自動停止（HALTED）、支出上限チェック、バックアップ（git + プロジェクトファイル領域）。
失敗を成功として記録しない：各ステップの終了コードのみで判定する。
"""
import argparse
import csv
import datetime as dt
import json
import os
import shutil
import socket
import subprocess
import sys
import tarfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
JST = dt.timezone(dt.timedelta(hours=9))
STATE = ROOT / "STATE.json"
TASKS = ROOT / "TASKS.json"
APPROVALS = ROOT / "APPROVALS.json"
RUN_LOG = ROOT / "RUN_LOG.jsonl"
PROGRESS = ROOT / "PROGRESS.md"
COSTS = ROOT / "COSTS.csv"
KPI = ROOT / "KPI.csv"
LOCK_DIR = ROOT / "operations" / "locks"
CKPT_DIR = ROOT / "operations" / "checkpoints"
BACKUP_DIR = Path(os.environ.get("AIW_BACKUP_DIR", "/mnt/project-files/ai-works/backups"))
PY = sys.executable

JOBS = {
    "research": {"time": "06:00", "ai": "市場・競合調査を1テーマ進める（TASKS.json の category=research を優先）。research/ に出典・確認日・事実/推測を区別して保存。",
                 "steps": [["research_lint", [PY, "scripts/checks.py", "research"]]]},
    "content": {"time": "07:00", "ai": "TASKS.json の category=content を優先度順に実施（1回の上限：プロンプト10本・教材1本・翻訳）。data/ のマスターを編集し、言語版は data/i18n/ に作成して i18n.py stamp。",
                "steps": [["sample_data", [PY, "scripts/gen_sample_data.py"]], ["i18n_check", [PY, "scripts/i18n.py", "status", "--fail-on-stale"]],
                          ["build", [PY, "scripts/build_content.py"]], ["tests", [PY, "-m", "unittest", "discover", "-s", "tests", "-q"]]]},
    "qc": {"time": "12:00", "ai": "quality-control/latest.md の不合格項目と TASKS.json の category=qc を修正する。専門判断が必要なものは APPROVALS.json へ。",
           "steps": [["tests", [PY, "-m", "unittest", "discover", "-s", "tests", "-q"]], ["qc_report", [PY, "quality-control/run_qc.py"]]]},
    "web": {"time": "18:00", "ai": "TASKS.json の category=web を1件実装する（Webアプリ・LP）。",
            "steps": [["build", [PY, "scripts/build_content.py", "--no-pdf"]], ["site", [PY, "scripts/build_site.py"]], ["web_smoke", [PY, "tests/web_smoke.py"]]]},
    "metrics": {"time": "22:00", "ai": "scripts/metrics.py の出力をもとに reports/daily/YYYY-MM-DD.md に日次レポート（日本語）を書く。未確認の数字は未確認と書く。",
                "steps": [["metrics", [PY, "scripts/metrics.py"]]]},
    "video": {"time": "00:00", "ai": "原則なし（定型処理のみ）。失敗した場合のみ原因を調査して TASKS.json に追加。",
              "steps": [["videos", [PY, "video-factory/pipeline.py", "--lang", "ja,en", "--all-shorts", "--all-explainers"]], ["build", [PY, "scripts/build_content.py", "--no-pdf"]]]},
}
MAX_RETRIES = 3
HALT_AFTER = 3  # 同一ジョブが連続で失敗したら停止
LOCK_STALE_SEC = 3 * 3600


def now():
    return dt.datetime.now(JST)


def jload(p, d):
    try:
        return json.loads(Path(p).read_text(encoding="utf-8"))
    except FileNotFoundError:
        return d


def jsave(p, o):
    tmp = Path(str(p) + ".tmp")
    tmp.write_text(json.dumps(o, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    tmp.replace(p)


def log_run(rec):
    with open(RUN_LOG, "a", encoding="utf-8") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")


def month_spend():
    if not COSTS.exists():
        return 0
    ym = now().strftime("%Y-%m")
    tot = 0
    with open(COSTS, encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r["date"].startswith(ym):
                tot += float(r["amount_jpy"] or 0)
    return tot


def check_budget(amount_jpy):
    """支出前に必ず呼ぶ。上限超過なら False（処理しない）。"""
    cap = jload(STATE, {}).get("budget", {}).get("monthly_cap_jpy", 0)
    return month_spend() + amount_jpy <= cap


# ---------------- ロック ----------------
def acquire(job):
    LOCK_DIR.mkdir(parents=True, exist_ok=True)
    lk = LOCK_DIR / f"{job}.lock"
    if lk.exists():
        info = jload(lk, {})
        age = time.time() - info.get("ts", 0)
        if age < LOCK_STALE_SEC:
            return False, info
        lk.unlink()  # 古いロックは破棄（異常終了からの復旧）
    jsave(lk, {"ts": time.time(), "host": socket.gethostname(), "pid": os.getpid(), "started": now().isoformat()})
    return True, None


def release(job):
    (LOCK_DIR / f"{job}.lock").unlink(missing_ok=True)


# ---------------- コマンド ----------------
def cmd_start(job):
    if git("remote").stdout.strip() and not git("status", "--porcelain").stdout.strip():
        git("pull", "--rebase", "origin", "main")  # 前回の続きから始める
    st = jload(STATE, {})
    if job not in JOBS:
        sys.exit(f"unknown job {job}")
    halted = st.get("halted", {}).get(job)
    ok, info = acquire(job)
    print(f"=== AI WORKS {job} ({JOBS[job]['time']} JST) {now().isoformat(timespec='minutes')} ===")
    if not ok:
        print(f"DUPLICATE: 同じジョブが実行中です（{info}）。このジョブは実行せず終了してください。")
        log_run({"ts": now().isoformat(), "job": job, "event": "skipped_duplicate", "status": "skipped"})
        sys.exit(3)
    if halted:
        print(f"HALTED: {halted}\n→ 作業せず原因を調査し、APPROVALS.json に報告してから `orchestrator.py finish --job {job} --status halted` を実行。")
    st.setdefault("runs", {})[job] = {"started": now().isoformat(), "status": "running"}
    jsave(STATE, st)
    tasks = jload(TASKS, {"tasks": []})["tasks"]
    open_t = sorted([t for t in tasks if t["status"] in ("todo", "doing")], key=lambda t: (t.get("priority", 9), t["id"]))
    appr = [a for a in jload(APPROVALS, {"items": []})["items"] if a["status"] == "pending"]
    last = []
    if RUN_LOG.exists():
        last = [json.loads(x) for x in RUN_LOG.read_text(encoding="utf-8").strip().splitlines()[-8:] if x.strip()]
    print(f"\n[状態] phase={st.get('phase')} 予算上限={st.get('budget',{}).get('monthly_cap_jpy')}円 今月支出={month_spend()}円")
    print(f"[前回までの実行]"); [print(f"  {r.get('ts','')[:16]} {r.get('job')} {r.get('status')} {r.get('note','')[:80]}") for r in last]
    print(f"\n[このジョブのAI作業] {JOBS[job]['ai']}")
    print(f"\n[未完了タスク 上位]")
    for t in open_t[:12]:
        print(f"  {t['id']} P{t.get('priority')} [{t.get('category')}] {t['title']} ({t['status']})")
    decs = [t for t in tasks if t.get("category") == "decision" and t["status"] in ("todo", "doing")]
    print(f"\n[判断ルール] 選択肢のある判断は operations/DECISION_POLICY.md の手順で処理する。"
          f"費用0円・非公開・取り消し可能などの8条件をすべて満たす判断は自分で決めて scripts/decide.py record で記録（1ジョブ3件まで）。"
          f"1つでも該当すれば APPROVALS.json へ。経営者に「どちらにしますか」と聞かない。")
    print(f"[未決の判断] {len(decs)}件")
    for t in decs[:5]:
        print(f"  {t['id']} {t['title']}")
    print(f"\n[承認待ち] {len(appr)}件（承認待ちでも独立作業は進める）")
    for a in appr[:10]:
        print(f"  {a['id']} {a['title']}")


def run_steps(job, resume=True):
    CKPT_DIR.mkdir(parents=True, exist_ok=True)
    ck_p = CKPT_DIR / f"{job}.json"
    ck = jload(ck_p, {}) if resume else {}
    if ck.get("date") != now().strftime("%Y-%m-%d"):
        ck = {"date": now().strftime("%Y-%m-%d"), "done": []}
    results = []
    for name, cmd in JOBS[job]["steps"]:
        if name in ck["done"]:
            results.append({"step": name, "status": "skipped_done"})
            continue
        ok, out = False, ""
        for attempt in range(1, MAX_RETRIES + 1):
            t = time.time()
            r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, timeout=3 * 3600)
            out = (r.stdout[-1500:] + "\n" + r.stderr[-1500:]).strip()
            if r.returncode == 0:
                ok = True
                results.append({"step": name, "status": "ok", "attempt": attempt, "sec": round(time.time() - t, 1)})
                break
            if r.returncode == 4:  # 4 = リトライしても無駄な失敗（入力不正・承認待ち等）
                break
            time.sleep(min(60, 5 * 2 ** (attempt - 1)))
        if not ok:
            results.append({"step": name, "status": "failed", "output": out})
            jsave(ck_p, ck)
            return False, results
        ck["done"].append(name)
        jsave(ck_p, ck)
    ck_p.unlink(missing_ok=True)
    return True, results


def cmd_run(job):
    ok, res = run_steps(job)
    st = jload(STATE, {})
    st.setdefault("runs", {}).setdefault(job, {})
    st["runs"][job].update({"steps": res, "deterministic_ok": ok})
    jsave(STATE, st)
    print(json.dumps(res, ensure_ascii=False, indent=1))
    sys.exit(0 if ok else 1)


def git(*a, check=False):
    return subprocess.run(["git", *a], cwd=ROOT, capture_output=True, text=True, check=check)


def backup():
    """プロジェクトファイル領域に tar.gz と git bundle を保存（最新14世代）。"""
    if not Path("/mnt/project-files").exists() and "AIW_BACKUP_DIR" not in os.environ:
        return "skipped (no project-files mount)"
    BACKUP_DIR.mkdir(parents=True, exist_ok=True)
    stamp = now().strftime("%Y%m%d-%H%M")
    bundle = BACKUP_DIR / f"ai-works-{stamp}.bundle"
    r = git("bundle", "create", str(bundle), "--all")
    snap = BACKUP_DIR / f"ai-works-{stamp}.tar.gz"
    with tarfile.open(snap, "w:gz") as tf:
        for p in ["STATE.json", "TASKS.json", "APPROVALS.json", "DECISIONS.md", "PROGRESS.md", "COSTS.csv", "KPI.csv", "RUN_LOG.jsonl"]:
            if (ROOT / p).exists():
                tf.add(ROOT / p, arcname=p)
    for pat, keep in (("ai-works-*.bundle", 3), ("ai-works-*.tar.gz", 30)):  # 履歴全体は GitHub にもあるため bundle は3世代
        old = sorted(BACKUP_DIR.glob(pat))[:-keep]
        for o in old:
            o.unlink()
    return "ok" if r.returncode == 0 else f"bundle failed: {r.stderr[-200:]}"


def sync_products(st):
    """STATE.json の商品情報（完成教材・プロンプト数）を教材データから数え直す。手で更新すると古いまま残るため。"""
    acc = st.get("products", {}).get("accounting-28days")
    if acc is None:
        return
    days = sorted(json.loads(p.read_text(encoding="utf-8"))["day"] for p in (ROOT / "data" / "lessons").glob("day*.json"))
    d = json.loads((ROOT / "data" / "prompts" / "accounting.json").read_text(encoding="utf-8"))
    n = len(d if isinstance(d, list) else d["prompts"])
    if (acc.get("lessons_complete"), acc.get("prompts")) != (days, n):
        acc.update({"lessons_complete": days, "prompts": n})
        st["updated"] = now().strftime("%Y-%m-%d")


def cmd_finish(job, status=None, note=""):
    st = jload(STATE, {})
    run = st.get("runs", {}).get(job, {})
    det_ok = run.get("deterministic_ok")
    if status is None:
        status = "succeeded" if det_ok else ("failed" if det_ok is False else "incomplete")
    fails = st.setdefault("consecutive_failures", {})
    fails[job] = 0 if status == "succeeded" else fails.get(job, 0) + (1 if status in ("failed", "incomplete") else 0)
    if fails[job] >= HALT_AFTER:
        st.setdefault("halted", {})[job] = f"{fails[job]}回連続失敗（{now().isoformat(timespec='minutes')}）。原因調査が必要"
    run.update({"finished": now().isoformat(), "status": status})
    st["runs"][job] = run
    st["last_run"] = {"job": job, "status": status, "at": now().isoformat()}
    sync_products(st)
    jsave(STATE, st)
    rec = {"ts": now().isoformat(), "job": job, "status": status, "steps": run.get("steps", []), "note": note,
           "host": socket.gethostname()}
    log_run(rec)
    with open(PROGRESS, "a", encoding="utf-8") as f:
        f.write(f"- {now().strftime('%Y-%m-%d %H:%M')} JST `{job}` → **{status}** {note}\n")
    git("add", "-A")
    c = git("commit", "-m", f"[{job}] {status}: {note[:60]}\n\nautomated run {now().isoformat(timespec='minutes')}")
    pushed = "no-remote"
    if git("remote").stdout.strip():
        pushed = "failed"
        for attempt in range(3):  # 他ジョブの push と競合した場合は取り込み直して再試行
            p = subprocess.run(["git", "-c", "push.negotiate=true", "push", "origin", "HEAD:main"], cwd=ROOT, capture_output=True, text=True)
            if p.returncode == 0:
                pushed = "ok"
                break
            pl = git("pull", "--rebase", "origin", "main")
            if pl.returncode != 0:
                git("rebase", "--abort")
                pushed = f"failed (rebase conflict): {pl.stderr[-200:]}"
                break
            pushed = f"failed: {p.stderr[-200:]}"
            time.sleep(5 * (attempt + 1))
    b = backup()
    release(job)
    print(json.dumps({"job": job, "status": status, "commit": c.returncode == 0, "push": pushed, "backup": b}, ensure_ascii=False))


def cmd_status():
    st = jload(STATE, {})
    print(json.dumps({k: st.get(k) for k in ("phase", "last_run", "halted", "consecutive_failures", "budget")}, ensure_ascii=False, indent=1))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["start", "run", "finish", "status", "all", "unhalt"])
    ap.add_argument("--job")
    ap.add_argument("--status")
    ap.add_argument("--note", default="")
    a = ap.parse_args()
    os.chdir(ROOT)
    if a.cmd == "start":
        cmd_start(a.job)
    elif a.cmd == "run":
        cmd_run(a.job)
    elif a.cmd == "finish":
        cmd_finish(a.job, a.status, a.note)
    elif a.cmd == "status":
        cmd_status()
    elif a.cmd == "unhalt":
        st = jload(STATE, {})
        st.get("halted", {}).pop(a.job, None)
        st.get("consecutive_failures", {}).pop(a.job, None)
        jsave(STATE, st)
    elif a.cmd == "all":
        try:
            cmd_start(a.job)
        except SystemExit as e:
            if e.code:
                sys.exit(e.code)
        if jload(STATE, {}).get("halted", {}).get(a.job):
            cmd_finish(a.job, "halted", "halted; skipped")
            sys.exit(2)
        ok, res = run_steps(a.job)
        st = jload(STATE, {})
        st["runs"][a.job].update({"steps": res, "deterministic_ok": ok})
        jsave(STATE, st)
        cmd_finish(a.job, None, a.note)
        sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
