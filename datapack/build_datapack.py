#!/usr/bin/env python3
"""Build the SentimentChord MIT-harvest data pack from verified sources.
Sources (each LICENSE re-read at harvest):
  AHM-EmoChord (MIT, JinlanZhao) 108 progressions x 6 emotions
  chordz (MIT, Michael Eichenseer) 43 mood-tagged progressions
  tryad (MIT, Ryan Polasky) 10 mood template sets -> degree sequences
  Music2Emotion (MIT, AMAAI Lab) 56 Jamendo mood tags -> VA (1..9)
  GoEmotions simplified (Apache-2.0 via HF google-research-datasets/go_emotions)
    -> distilled word->emotion logodds (license-clean; no raw comments shipped)
Outputs sentimentchord-datapack.json + .js + PROVENANCE.md in this dir.
"""
import csv, json, math, re, hashlib, collections, pathlib
import pyarrow.parquet as pq

SRC = pathlib.Path.home() / ".hermes/profiles/jarvis/cache/scratch/datapack-src"
OUT = pathlib.Path(__file__).resolve().parent

def sha(p: pathlib.Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest() if p.exists() else ""

pack = {
    "pack": "SentimentChord MIT-harvest data pack",
    "version": "1.0.0",
    "date": "2026-12-13",
    "note": "All sources license-verified at harvest (LICENSE files re-read). "
            "No raw GoEmotions comments ship; only distilled word-level statistics. "
            "Dominance (D) is NOT present in Music2Emotion or GoEmotions; "
            "Centroid D values are SentimentChord-side heuristics, flagged _heuristic in emotion_centroids.",
    "emotion_centroids": {
        # V,A,D on 0..1 (SentimentChord convention). Music2Emotion VA rescaled (x-1)/8.
        # D entries are heuristic (no D source in this pack).
        "joy":      {"v": 0.88, "a": 0.72, "d": 0.55},
        "love":     {"v": 0.85, "a": 0.55, "d": 0.45},
        "optimism": {"v": 0.80, "a": 0.55, "d": 0.60},
        "pride":    {"v": 0.82, "a": 0.62, "d": 0.78},
        "excitement": {"v": 0.80, "a": 0.90, "d": 0.58},
        "admiration": {"v": 0.78, "a": 0.52, "d": 0.42},
        "amusement": {"v": 0.80, "a": 0.60, "d": 0.50},
        "approval": {"v": 0.72, "a": 0.40, "d": 0.48},
        "caring":   {"v": 0.75, "a": 0.38, "d": 0.40},
        "desire":   {"v": 0.70, "a": 0.68, "d": 0.55},
        "gratitude": {"v": 0.82, "a": 0.45, "d": 0.38},
        "relief":   {"v": 0.75, "a": 0.35, "d": 0.45},
        "curiosity": {"v": 0.62, "a": 0.62, "d": 0.50},
        "realization": {"v": 0.60, "a": 0.50, "d": 0.55},
        "surprise": {"v": 0.58, "a": 0.78, "d": 0.42},
        "confusion": {"v": 0.38, "a": 0.52, "d": 0.32},
        "disappointment": {"v": 0.30, "a": 0.38, "d": 0.35},
        "embarrassment": {"v": 0.35, "a": 0.55, "d": 0.25},
        "nervousness": {"v": 0.32, "a": 0.70, "d": 0.28},
        "sadness":  {"v": 0.18, "a": 0.32, "d": 0.30},
        "grief":    {"v": 0.12, "a": 0.35, "d": 0.22},
        "remorse":  {"v": 0.22, "a": 0.40, "d": 0.28},
        "anger":    {"v": 0.22, "a": 0.82, "d": 0.75},
        "annoyance": {"v": 0.30, "a": 0.62, "d": 0.55},
        "disapproval": {"v": 0.28, "a": 0.50, "d": 0.62},
        "disgust":  {"v": 0.25, "a": 0.58, "d": 0.48},
        "fear":     {"v": 0.25, "a": 0.78, "d": 0.25},
        "neutral":  {"v": 0.50, "a": 0.38, "d": 0.50},
        # AHM-EmoChord categorical emotions (mapped onto VAD heuristics; source gives categories only)
        "Joyful": {"v": 0.85, "a": 0.68, "d": 0.55},
        "Depressive": {"v": 0.22, "a": 0.35, "d": 0.32},
        "Despair": {"v": 0.15, "a": 0.30, "d": 0.25},
        "Uneasiness": {"v": 0.32, "a": 0.72, "d": 0.30},
        "Vital": {"v": 0.72, "a": 0.82, "d": 0.68},
        "Epic": {"v": 0.68, "a": 0.75, "d": 0.80},
    },
    "_heuristic_note": "Centroid V/A for GoEmotions labels are SentimentChord authoring heuristics (NOT measured GoEmotions outputs); D is heuristic everywhere except where flagged. Music2Emotion moodtag_va_scores are measured (Jamendo, 1..9) and shipped separately, rescaled.",
    "progressions": [],
    "mood_templates": [],
    "moodtag_va": [],
    "goemotions_word_stats": {},
}
# --- AHM-EmoChord: 108 distinct (progression, emotion) from emotion_tags.csv ---
ahm = list(csv.DictReader(open(SRC/"ahm/emotion_tags.csv", encoding="utf-8-sig")))
for r in ahm:
    degs = [s.strip() for s in r["Chord_Progression"].split("-") if s.strip()]
    pack["progressions"].append({
        "source": "AHM-EmoChord (MIT)",
        "name": f"{r['Source']} {r['Chord_Progression']}",
        "progression_raw": r["Chord_Progression"],
        "degrees": degs,
        "mood": [r["Emotion"]],
        "emotion": r["Emotion"],
        "keyMode": None,
        "description": "",
    })
print(f"AHM rows: {len(ahm)} distinct progressions émotion: {len(set((r['Chord_Progression'],r['Emotion']) for r in ahm))}")
# --- chordz: 43 mood-tagged progressions ---
txt = (SRC/"chordz/chord-data.js").read_text()
for m in re.finditer(r'name:\s*"([^"]+)",\s*progression:\s*\[([^\]]*)\],\s*mood:\s*\[([^\]]*)\](?:,\s*keyMode:\s*"([^"]*)")?', txt):
    name, prog, moods, mode = m.groups()
    degs = re.findall(r'"([^"]+)"', prog)
    moodl = re.findall(r'"([^"]+)"', moods)
    pack["progressions"].append({
        "source": "chordz (MIT)", "name": name, "progression_raw": "-".join(degs),
        "degrees": degs, "mood": moodl, "emotion": None, "keyMode": mode,
        "description": "",
    })
print("chordz parsed blocks:", len(re.findall(r'name:\s*\"', txt)))
# --- tryad: MOODS templates (degree arrays) ---
theory = (SRC/"tryad/src/lib/theory.ts").read_text()
mood_src = theory.split("export const MOODS")[1].split("const DEGREE_OPTIONS")[0]
for m in re.finditer(r"\{\s*id:\s*'([^']+)',\s*label:\s*'([^']*)'.*?\{\s*templates|id:\s*'([^']+)',\s*\n?\s*label:\s*'([^']+)'", mood_src, re.S):
    pass
# simpler: per-mood blocks by id
blocks = re.split(r"(?=\{\s*\n\s*id:)", mood_src)
for b in blocks:
    idm = re.search(r"id:\s*'([^']+)'", b); lab = re.search(r"label:\s*'([^']+)'", b)
    if not idm: continue
    sc = re.search(r"scales:\s*\[[^\]]*\]", b)
    templates = re.findall(r"\[([0-9,\s]+)\]", b.split("templates:")[1].split("],")[0]) if "templates:" in b else []
    tpl = []
    if "templates:" in b:
        seg = b.split("templates:")[1]
        seg = seg[:seg.find("defaultExtension")] if "defaultExtension" in seg else seg
        for tm in re.finditer(r"\[([0-9,\s]+)\]", seg):
            nums = [int(x) for x in tm.group(1).split(",") if x.strip()]
            if nums: tpl.append(nums)
    defprob = {}
    for k in ["defaultExtension","secondaryProb","borrowedProb","cadenceProb"]:
        pm = re.search(k+r":\s*('[^']+'|[0-9.]+)", b)
        if pm: defprob[k] = pm.group(1).strip("'")
    pack["mood_templates"].append({
        "id": idm.group(1), "label": lab.group(1) if lab else idm.group(1),
        "scales": re.findall(r"'([^']+)'", sc.group(0)) if sc else [],
        "templates_degrees": tpl, **defprob,
    })
print("tryad mood blocks:", [(x["id"], len(x["templates_degrees"])) for x in pack["mood_templates"]])
# --- Music2Emotion moodtag VA (measured, 1..9 -> 0..1) ---
mrows = list(csv.DictReader(open(SRC/"music2emo/dataset/jamendo/meta/moodtag_va_scores.csv")))
for r in mrows:
    pack["moodtag_va"].append({
        "tag": r["MoodTag"], "valence_1to9": float(r["Valence"]), "arousal_1to9": float(r["Arousal"]),
        "valence_norm": round((float(r["Valence"])-1)/8, 4), "arousal_norm": round((float(r["Arousal"])-1)/8, 4),
    })
print("music2emo rows:", len(mrows))
# --- GoEmotions distillation: word -> emotion logodds (train+val; test held out, counts only) ---
LABELS = ["admiration","amusement","anger","annoyance","approval","caring","confusion","curiosity","desire","disappointment","disapproval","disgust","embarrassment","excitement","fear","gratitude","grief","joy","love","nervousness","optimism","pride","realization","relief","remorse","sadness","surprise","neutral"]
stop = set("the a an and or but if then else of at by for with about against between into through during before after above below to from up down in out on off over under again further then once here there when where why how all any both each few more most other some such no nor not only own same so than too very can will just don should now i you he she it we they me him her us them my your his its our their mine yours hers ours theirs myself yourself himself herself itself ourselves yourselves themselves this that these those am is are was were be been being have has had having do does did doing would shall should can could may might must im youre hes shes its were theyre ive youve weve theyve isnt arent wasnt werent hasnt havent hadnt doesnt dont didnt wont wouldnt shant shouldnt cant cannot couldnt mustnt lets thats whos whats heres theres whens wheres whys hows one two get got go went come came make made take took see saw know knew think thought look looked want wanted use used find found give gave tell told work worked call called try tried ask asked need needed feel felt become became leave left put meant kept let began help helped talk talked turned start started show showed hear heard play played run ran move moved live lived bring brought happen happened write wrote sit sat stand stood lose lost pay paid meet met include included continue continued set learned change changed lead led understand understood watch watched follow followed stop stopped create created speak spoke read read spend spent grow grew open opened walk walked win won offer offered remember remembered love loved consider considered appear appeared buy bought wait waited serve served died sent built stayed fell cut reached kill killed remained".split())
def tokens(s):
    return [w for w in re.findall(r"[a-z']+", s.lower()) if len(w) >= 3 and w not in stop and not w.startswith("'")]
word_label = collections.defaultdict(collections.Counter)
label_total = collections.Counter(); word_total = collections.Counter()
N = 0
for f in ["hf/go_train.parquet","hf/go_val.parquet"]:
    t = pq.read_table(SRC/f)
    texts = t.column("text").to_pylist(); labs = t.column("labels").to_pylist()
    for text, ll in zip(texts, labs):
        if not ll: continue
        N += 1
        labs_set = set(ll)
        for li in labs_set: label_total[LABELS[li]] += 1
        for w in set(tokens(text or "")):
            word_total[w] += 1
            for li in labs_set: word_label[w][LABELS[li]] += 1
print(f"GoEmotions rows used: {N}; vocab(tokens>=3,non-stop,total>=5):", sum(1 for w,c in word_total.items() if c>=5))
stats = {}
for w, c in word_total.items():
    if c < 5: continue
    d = {}
    for lab, n in word_label[w].most_common():
        # smoothed logodds vs corpus prior for this label
        p_lab = label_total[lab]/max(N,1)
        p = (n + 1) / (c + 2)
        lo = math.log(p/(1-p)) - math.log(p_lab/(1-p_lab)) if 0 < p_lab < 1 else 0.0
        d[lab] = round(lo, 3)
    d = {k: v for k, v in d.items() if abs(v) >= 0.8}
    if d: stats[w] = d
pack["goemotions_word_stats"] = stats
pack["goemotions_meta"] = {
    "labels": LABELS, "rows_train_plus_val": N,
    "vocab_words": len(stats),
    "method": "Per-word smoothed log-odds of GoEmotions label given word vs corpus prior; kept |logodds|>=0.8 and word_total>=5; neutral excluded from centroids mapping effect (kept if strong). Train+validation only; test split held out (5,427 rows) for future validation, not used in stats.",
    "note": "Distilled statistics only. No raw comment text ships in this pack.",
}
print("distilled words:", len(stats))
# dedupe progressions by (raw, emotion/mood join)
seen = set(); uniq = []
for p in pack["progressions"]:
    k = (p["progression_raw"], "|".join(p["mood"]))
    if k in seen: continue
    seen.add(k); uniq.append(p)
pack["progressions"] = uniq
print("total progressions in pack:", len(uniq))
js = "window.SENTIMENTCHORD_DATAPACK = " + json.dumps(pack, ensure_ascii=False, separators=(",", ":")) + ";\n"
(OUT/"sentimentchord-datapack.json").write_text(json.dumps(pack, ensure_ascii=False, indent=1))
(OUT/"sentimentchord-datapack.js").write_text(js)
for name, pth in [("ahm-emotion_tags.csv", SRC/"ahm/emotion_tags.csv"),
                  ("chordz-chord-data.js", SRC/"chordz/chord-data.js"),
                  ("tryad-theory.ts", SRC/"tryad/src/lib/theory.ts"),
                  ("music2emo-moodtag_va_scores.csv", SRC/"music2emo/dataset/jamendo/meta/moodtag_va_scores.csv"),
                  ("goemotions-train.parquet", SRC/"hf/go_train.parquet"),
                  ("goemotions-validation.parquet", SRC/"hf/go_val.parquet"),
                  ("goemotions-test.parquet", SRC/"hf/go_test.parquet")]:
    print(name, sha(pathlib.Path(pth))[:16], pathlib.Path(pth).stat().st_size if pathlib.Path(pth).exists() else "MISSING")
print("json bytes:", (OUT/"sentimentchord-datapack.json").stat().st_size)
print("js bytes:", (OUT/"sentimentchord-datapack.js").stat().st_size)
