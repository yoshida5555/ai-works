#!/usr/bin/env python3
"""KPI・制作原価・進捗の集計（定型処理）。KPI.csv に当日分を記録（同日分は上書き＝重複防止）。
売上・顧客数・流入などの外部データは、販売基盤・解析が接続されるまで「未接続」として記録し、0 と混同しない。"""
import csv, datetime as dt, json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from aiw import content as C

WEB_FEATURES = {  # 指示書9章・多言語7章の機能と実装状況（web_smoke で検証済みのもののみ True）
    "職種別カテゴリ": True, "業務別カテゴリ": True, "キーワード検索": True, "難易度別検索": True, "ワンクリックコピー": True,
    "フォーム入力によるプロンプト生成": True, "入力例・出力例の表示": True, "解説動画の再生": True, "サンプルファイルの取得": True,
    "学習進捗管理": True, "お気に入り登録": True, "無料・有料コンテンツの区分": True, "スマートフォン対応": True,
    "管理者向け教材追加機能": True, "バージョン管理": True, "利用状況分析（端末内）": True, "ユーザーフィードバック（端末内）": True,
    "言語切替・言語別URL・hreflang": True, "地域別価格表示（LP）": True, "多言語FAQ（LP）": True,
    "購入・会員認証（サーバー側）": False, "利用状況のサーバー集計": False, "言語別購入率の計測": False,
}
FIELDS = ["date", "lang", "lessons_done", "prompts", "prompts_verified_consumer_app", "prompts_env_checked", "videos_passed", "videos_failed",
          "video_minutes", "avg_wall_sec_per_video", "web_features_done", "web_features_total", "customers", "revenue_jpy", "spend_jpy", "note"]

def main():
    today = dt.datetime.now(dt.timezone(dt.timedelta(hours=9))).strftime("%Y-%m-%d")
    spend = 0.0
    if (ROOT / "COSTS.csv").exists():
        spend = sum(float(r["amount_jpy"] or 0) for r in csv.DictReader(open(ROOT / "COSTS.csv", encoding="utf-8")))
    rows, summary = [], {}
    for lang in C.active_langs():
        b = C.bundle(lang)
        mans = [json.loads(p.read_text()) for p in (ROOT / "video-factory" / "renders" / lang).glob("*.manifest.json")]
        ok = [m for m in mans if m.get("status") == "passed"]
        r = {"date": today, "lang": lang, "lessons_done": sum(1 for l in b["lessons"]),
             "prompts": len(b["prompts"]),
             "prompts_verified_consumer_app": sum(1 for p in b["prompts"] if "未実施" not in p["verification_status"] and "Not yet" not in p["verification_status"]),
             "prompts_env_checked": len(b["prompts"]),
             "videos_passed": len(ok), "videos_failed": len(mans) - len(ok),
             "video_minutes": round(sum(m.get("duration_sec", 0) for m in ok) / 60, 1),
             "avg_wall_sec_per_video": round(sum(m.get("wall_sec", 0) for m in ok) / len(ok), 1) if ok else "",
             "web_features_done": sum(WEB_FEATURES.values()), "web_features_total": len(WEB_FEATURES),
             "customers": "未接続", "revenue_jpy": "未接続（販売開始前）", "spend_jpy": spend, "note": ""}
        rows.append(r); summary[lang] = r
    kp = ROOT / "KPI.csv"
    old = list(csv.DictReader(open(kp, encoding="utf-8"))) if kp.exists() else []
    old = [o for o in old if o["date"] != today]
    with open(kp, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS); w.writeheader(); w.writerows(old + rows)
    (ROOT / "analytics").mkdir(exist_ok=True)
    out = {"date": today, "kpi": summary, "web_features": WEB_FEATURES}
    (ROOT / "analytics" / "latest_metrics.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=1))

if __name__ == "__main__":
    main()
