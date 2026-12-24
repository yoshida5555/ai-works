"""マスターコンテンツ（ja）と言語別ローカライズの読み込み・統合・差分検出。

- マスター: data/{curriculum.json, common_steps.json, prompts/*.json, lessons/*.json, videos/*.json}
- ローカライズ: data/i18n/<lang>/ に同じ相対パスで置く。テキスト項目のみを上書きする（部分的でよい）。
- 各ローカライズ項目は `_source_hash` にマスターのハッシュを持ち、マスター更新時に stale を検出する。
"""
import copy
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data"


def load_json(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def save_json(p, obj):
    p = Path(p)
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix(p.suffix + ".tmp")
    tmp.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    tmp.replace(p)


def locales():
    return load_json(DATA / "locales.json")


def active_langs():
    return [k for k, v in locales()["locales"].items() if v.get("status") == "active"]


def item_hash(obj):
    o = {k: v for k, v in obj.items() if not k.startswith("_")} if isinstance(obj, dict) else obj
    return hashlib.sha256(json.dumps(o, ensure_ascii=False, sort_keys=True).encode()).hexdigest()[:16]


def deep_merge(master, local):
    """local の値で master を上書き。dict は再帰、同じ長さの dict リストは要素ごとに統合。"""
    if isinstance(master, dict) and isinstance(local, dict):
        out = copy.deepcopy(master)
        for k, v in local.items():
            if k.startswith("_"):
                continue
            out[k] = deep_merge(master[k], v) if k in master else copy.deepcopy(v)
        return out
    if (isinstance(master, list) and isinstance(local, list) and len(master) == len(local)
            and all(isinstance(x, dict) for x in master + local)):
        return [deep_merge(m, l) for m, l in zip(master, local)]
    return copy.deepcopy(local)


# ---- マスターの単位（アイテム）一覧 ----
def master_units():
    """(相対パス, アイテムID, master_obj) を列挙。配列ファイルは要素単位、その他はファイル単位。"""
    units = []
    for p in sorted(DATA.glob("prompts/*.json")):
        for it in load_json(p):
            units.append((p.relative_to(DATA).as_posix(), it["id"], it))
    for sub in ("lessons", "videos"):
        for p in sorted(DATA.glob(f"{sub}/*.json")):
            o = load_json(p)
            units.append((p.relative_to(DATA).as_posix(), o["id"], o))
    for name in ("curriculum.json", "common_steps.json", "landing.json", "samples.json"):
        units.append((name, name, load_json(DATA / name)))
    return units


def local_path(lang, rel):
    return DATA / "i18n" / lang / rel


def load_local(lang, rel, item_id):
    p = local_path(lang, rel)
    if not p.exists():
        return None
    o = load_json(p)
    if isinstance(o, list):
        for it in o:
            if it.get("id") == item_id:
                return it
        return None
    return o


def resolved(lang, rel, item_id, master):
    """言語版を返す。(obj, status) status: master / ok / stale / missing"""
    if lang == locales()["master"]:
        return master, "master"
    loc = load_local(lang, rel, item_id)
    if loc is None:
        return master, "missing"
    status = "ok" if loc.get("_source_hash") == item_hash(master) else "stale"
    return deep_merge(master, loc), status


def i18n_status(lang):
    rows = []
    for rel, iid, m in master_units():
        _, st = resolved(lang, rel, iid, m)
        rows.append({"file": rel, "id": iid, "status": st})
    return rows


def stamp(lang, only_ids=None):
    """翻訳済みファイルに現在のマスターハッシュを記録（翻訳ジョブ完了時に呼ぶ）。"""
    n = 0
    for rel, iid, m in master_units():
        if only_ids and iid not in only_ids:
            continue
        p = local_path(lang, rel)
        if not p.exists():
            continue
        o = load_json(p)
        if isinstance(o, list):
            for it in o:
                if it.get("id") == iid:
                    it["_source_hash"] = item_hash(m)
                    n += 1
        else:
            o["_source_hash"] = item_hash(m)
            n += 1
        save_json(p, o)
    return n


def bundle(lang):
    """Web・PDF・動画が使う言語別の統合データ。"""
    loc = locales()
    cur_m = load_json(DATA / "curriculum.json")
    cur, cur_st = resolved(lang, "curriculum.json", "curriculum.json", cur_m)
    steps, _ = resolved(lang, "common_steps.json", "common_steps.json", load_json(DATA / "common_steps.json"))
    dep = loc["region_dependent_content"]["prompt_dependency"]
    prompts = []
    for p in sorted(DATA.glob("prompts/*.json")):
        rel = p.relative_to(DATA).as_posix()
        for it in load_json(p):
            r, st = resolved(lang, rel, it["id"], it)
            r["_i18n"] = st
            r["region_dependency"] = dep.get(it["id"], "unknown")
            r["sale_ready"] = (lang == loc["master"] or (st == "ok" and dep.get(it["id"]) == "low"))
            prompts.append(r)
    lessons = []
    for p in sorted(DATA.glob("lessons/*.json")):
        m = load_json(p)
        r, st = resolved(lang, p.relative_to(DATA).as_posix(), m["id"], m)
        r["_i18n"] = st
        lessons.append(r)
    videos = []
    for p in sorted(DATA.glob("videos/*.json")):
        m = load_json(p)
        r, st = resolved(lang, p.relative_to(DATA).as_posix(), m["id"], m)
        r["_i18n"] = st
        videos.append(r)
    return {"lang": lang, "locale": loc["locales"][lang], "curriculum": cur, "curriculum_i18n": cur_st,
            "common_steps": steps, "prompts": prompts, "lessons": lessons, "videos": videos}
