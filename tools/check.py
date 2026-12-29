#!/usr/bin/env python3
"""A kérdésbank ellenőrzője. Használat: python3 tools/check.py [témák...]  (üresen: mind)"""
import json, pathlib, re, sys, unicodedata

ROOT = pathlib.Path(__file__).resolve().parent.parent
EXAMS = json.loads((ROOT / "exams.json").read_text(encoding="utf-8"))
TYPES = {t["id"]: set(e["types"]) for e in EXAMS.values() for t in e["topics"]}
KEYS = {"id", "type", "level", "question", "code", "options", "pairs", "extra", "answers", "explanation", "learnMore", "checkedAt"}
BANNED = re.compile(r"mindegyik (helyes|igaz)|egyik sem (helyes|igaz)|a fentiek|(?-i:\b[Aa]z? [A-D] válasz)", re.I)
errors, notes, seen_ids, seen_texts = [], [], {}, {}


def err(q, text): errors.append(f"{q}: {text}")


def plain(text): return re.sub(r"[\s`*_]+", " ", text).strip().lower()


def check_question(topic, q):
    name = q.get("id", "?")
    if not re.fullmatch(re.escape(topic) + r"-\d{3}", name): err(name, f"az azonosító alakja: {topic}-001")
    if name in seen_ids: err(name, "ez az azonosító már szerepel")
    seen_ids[name] = topic
    for key in set(q) - KEYS: err(name, f"ismeretlen mező: {key}")
    for key in ("type", "level", "question", "explanation", "learnMore", "checkedAt"):
        if not q.get(key): err(name, f"hiányzik: {key}")
    text = plain(q.get("question", "")) + plain("".join(q.get("code", {}).get("lines", [])))
    if text in seen_texts: err(name, f"ugyanaz a kérdés, mint {seen_texts[text]}")
    seen_texts[text] = name
    kind = q.get("type")
    if topic != "example" and kind not in TYPES[topic]: err(name, f"ez a típus ezen a vizsgán nincs: {kind}")
    if q.get("level") not in (1, 2, 3): err(name, "a level 1, 2 vagy 3")
    if BANNED.search(json.dumps(q, ensure_ascii=False)): err(name, "tiltott fordulat (lásd README, „Írási szabályok”)")
    if "code" in q and not (q["code"].get("language") and isinstance(q["code"].get("lines"), list)): err(name, "code: language és lines (soronként egy szöveg)")
    if len(q.get("code", {}).get("lines", [])) > 12: err(name, "a kód legfeljebb 12 soros")
    more = q.get("learnMore", {})
    if not (("note" in more and "chapter" in more) or ("url" in more and "title" in more and more["url"].startswith("https://"))): err(name, "learnMore: note + chapter vagy url (https) + title")
    if kind in ("single", "multiple"):
        options = q.get("options", [])
        good = sum(o.get("correct") is True for o in options)
        if not 3 <= len(options) <= 6: err(name, "3–6 válasz kell")
        if kind == "single" and good != 1: err(name, f"pontosan egy jó válasz kell, most {good}")
        if kind == "multiple" and not (good >= 2 and good < len(options)): err(name, "legalább két jó és egy rossz válasz kell")
        if kind == "multiple" and "Jelöld be" not in q.get("question", ""): err(name, "a kérdés mondja ki, hogy több jó válasz lehet: „Jelöld be …!”")
        if len({plain(o.get("text", "")) for o in options}) != len(options): err(name, "két egyforma válasz")
        for o in options:
            if not isinstance(o.get("correct"), bool) or not o.get("why"): err(name, f"correct (true/false) és why kell: {o.get('text')}")
    elif kind == "matching":
        pairs = q.get("pairs", [])
        if not 3 <= len(pairs) <= 6: err(name, "3–6 pár kell")
        if not all(p.get("left") and p.get("right") for p in pairs): err(name, "minden párhoz left és right kell")
        rights = [plain(p.get("right", "")) for p in pairs] + [plain(x) for x in q.get("extra", [])]
        if len(set(rights)) != len(rights) or len({plain(p.get("left", "")) for p in pairs}) != len(pairs): err(name, "a párok két oldala nem lehet ismétlődő")
    elif kind == "fill":
        if q.get("question", "").count("____") != 1: err(name, "pontosan egy ____ kell a kérdésbe")
        if not q.get("answers") or not all(isinstance(a, str) and a.strip() for a in q["answers"]): err(name, "answers: az elfogadott válaszok listája")
        elif any(" " in a.strip() for a in q["answers"]): err(name, "a kiegészítés egyetlen szó vagy szám legyen")
        else:
            bare = lambda a: "".join(c for c in unicodedata.normalize("NFD", a.lower()) if not unicodedata.combining(c))
            given = {a.lower() for a in q["answers"]}
            for a in q["answers"]:
                if bare(a) not in given: err(name, f"az ékezet nélküli alak is kell: {bare(a)}")
    else: err(name, f"ismeretlen típus: {kind}")


names = sys.argv[1:] or sorted(p.stem for p in (ROOT / "questions").glob("*.json"))
for topic in names:
    if topic != "example" and topic not in TYPES: errors.append(f"{topic}: nincs ilyen téma az exams.json-ban"); continue
    try: data = json.loads((ROOT / "questions" / f"{topic}.json").read_text(encoding="utf-8"))
    except (OSError, ValueError) as e: errors.append(f"{topic}: {e}"); continue
    if data.get("topic") != topic: errors.append(f"{topic}: a topic mező nem egyezik a fájlnévvel")
    questions = data.get("questions", [])
    for q in questions: check_question(topic, q)
    count = lambda key, value: sum(q.get(key) == value for q in questions)
    single = [q for q in questions if q.get("type") == "single" and q.get("options")]
    longest = sum(max(q["options"], key=lambda o: len(plain(o.get("text", "")))).get("correct") is True for q in single)
    notes.append(f"{topic}: {len(questions)} kérdés | " + ", ".join(f"{t} {count('type', t)}" for t in ("single", "multiple", "matching", "fill")) + " | nehézség " + "/".join(str(count("level", n)) for n in (1, 2, 3)) + (f" | a jó válasz a leghosszabb: {longest}/{len(single)}" + (" (SOK: a diák kitalálja)" if len(single) >= 5 and longest > len(single) * 0.45 else "") if single else ""))
print("\n".join(notes))
if errors: print("\n".join(["", f"{len(errors)} hiba:"] + errors)); sys.exit(1)
print("\nRendben.")
