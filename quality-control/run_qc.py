#!/usr/bin/env python3
"""品質検査レポート（定型処理）。制作工程とは独立して実行し、結果を quality-control/latest.{md,json} に保存。
自動で保証できない観点（専門的正確性・最新ツール仕様・ネイティブ品質）は「人のレビュー待ち」として明示する。"""
import datetime as dt, json, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from aiw import content as C
sys.path.insert(0, str(ROOT / "quality-control"))
import field_test as FT
import backtranslation as BT
PY = sys.executable

def run(cmd):
    r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
    return r.returncode == 0, (r.stdout + r.stderr)[-1200:]

def main():
    now = dt.datetime.now(dt.timezone(dt.timedelta(hours=9))).strftime("%Y-%m-%d %H:%M")
    res = {"generated": now, "automated": {}, "videos": [], "human_review": []}
    ok, out = run([PY, "-m", "unittest", "discover", "-s", "tests", "-q"]); res["automated"]["unit_tests（構造・数値照合・禁止事項）"] = {"pass": ok, "log": out[-400:]}
    for lang in C.active_langs():
        if lang != "ja":
            ok, out = run([PY, "scripts/i18n.py", "qa", "--lang", lang]); res["automated"][f"translation_qa_{lang}（プレースホルダー・数値・未翻訳・文字化け）"] = {"pass": ok, "log": out[-400:]}
    wj = ROOT / "quality-control" / "web_smoke.json"
    if wj.exists():
        w = json.loads(wj.read_text()); res["automated"]["web_smoke（PC/スマホ・主要機能）"] = {"pass": not w["failed"], "log": f"{sum(1 for r in w['results'] if r[1])}/{len(w['results'])} passed; failed={w['failed']}"}
    for lang in C.active_langs():
        for p in sorted((ROOT / "video-factory" / "renders" / lang).glob("*.manifest.json")):
            m = json.loads(p.read_text())
            res["videos"].append({"id": m["id"], "lang": lang, "status": m.get("status"), "duration": m.get("duration_sec"), "wall_sec": m.get("wall_sec"),
                                  "failed": [k for k, v in m.get("qc", {}).get("checks", {}).items() if not v["ok"]]})
    for lang in C.active_langs():
        for l in C.bundle(lang)["lessons"]:
            if l["expert_review"]["required"] and l["expert_review"]["status"] != "approved":
                res["human_review"].append(f"[{lang}] Day {l['day']} 専門家レビュー待ち：{l['expert_review']['reason']}")
        for pr in C.bundle(lang)["prompts"]:
            if lang != "ja" and pr["region_dependency"] != "low":
                res["human_review"].append(f"[{lang}] {pr['id']} 地域依存（{pr['region_dependency']}）：現地の会計専門家の確認まで販売不可")
    for lang in C.active_langs():
        if lang != "ja":
            bt_rows, bt_err, bt_line = BT.report(lang)
            res["automated"][f"backtranslation_{lang}（逆翻訳による意味チェック）"] = {"pass": not bt_err, "log": bt_line + ("; " + "; ".join(bt_err) if bt_err else "")}
            todo = sum(1 for r in bt_rows if r["state"] != "ok")
            if todo:
                res["human_review"].append(f"[{lang}] 逆翻訳チェック未実施・再確認待ち {todo} 件（qc ジョブで実施。quality-control/i18n/{lang}/backtranslation.md）")
    FT.build()
    ft_lines, ft_errors = FT.report_lines()
    res["automated"]["field_test_log（実地検証の記録様式）"] = {"pass": not ft_errors, "log": "; ".join(ft_errors) or "OK"}
    res["human_review"] += ft_lines
    res["human_review"] += ["[en] 英語版のネイティブ話者レビュー未実施（依頼文・レビューシート：quality-control/native-review/。依頼は A-010 の承認後）", "[全言語] 動画ナレーションの人による試聴確認は未実施（自動検査のみ）",
                            "[全言語] 法務ページは下書き（弁護士確認・事業者情報の記入が必要）"]
    rubric = [("初心者でも操作できるか", "一部自動", "手順をボタン単位に分解・用語説明あり。実ユーザーテストは未実施"),
              ("実務上の有用性", "人のレビュー待ち", "専門家・利用者の評価が必要"),
              ("プロンプトが実際に機能するか", "一部自動", "制作環境(Claude)で確認済み。他AI・消費者アプリは未検証"),
              ("入力例と出力例の整合", "自動", "サンプルデータからの再計算とテストで照合"),
              ("数値計算の正確性", "自動", "Decimalで再計算しテスト"),
              ("最新のツール仕様との整合", "人のレビュー待ち", "UIは変わるため確認日を明記。月次で再確認タスク"),
              ("専門的な誤りがないか", "人のレビュー待ち", "会計・税務の判断を含む教材は専門家レビュー待ち"),
              ("機密情報漏洩リスク", "自動＋設計", "全教材に入力禁止情報を表示。データは架空のみ"),
              ("著作権", "設計", "素材は自作・TTSは商用可ライセンス（表記あり）・競合文章の複製なし"),
              ("価格に見合う価値", "未検証", "顧客検証（無料配布後のアンケート）が必要")]
    res["rubric"] = rubric
    allpass = all(v["pass"] for v in res["automated"].values()) and all(v["status"] == "passed" for v in res["videos"])
    res["automated_all_pass"] = allpass
    (ROOT / "quality-control" / "latest.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    md = [f"# 品質検査レポート（{now} JST）", "", f"自動検査の総合判定：**{'合格' if allpass else '不合格あり'}**", "", "## 自動検査", "| 検査 | 結果 | 詳細 |", "|---|---|---|"]
    md += [f"| {k} | {'✅' if v['pass'] else '❌'} | {v['log'].strip().splitlines()[-1] if v['log'].strip() else ''} |" for k, v in res["automated"].items()]
    md += ["", "## 動画", "| ID | 言語 | 判定 | 尺(秒) | 制作時間(秒) | 不合格項目 |", "|---|---|---|---|---|---|"]
    md += [f"| {v['id']} | {v['lang']} | {v['status']} | {v['duration']} | {v['wall_sec']} | {', '.join(v['failed'])} |" for v in res["videos"]]
    md += ["", "## 評価観点（指示書15章）", "| 観点 | 方法 | 状況 |", "|---|---|---|"] + [f"| {a} | {b} | {c} |" for a, b, c in rubric]
    md += ["", "## 人のレビュー待ち（AIレビューだけでは保証しない）"] + [f"- {x}" for x in res["human_review"]]
    (ROOT / "quality-control" / "latest.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print("\n".join(md[:12]))
    sys.exit(0 if allpass else 1)

if __name__ == "__main__":
    main()
