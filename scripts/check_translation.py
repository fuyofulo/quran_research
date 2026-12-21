"""Check the close-to-the-Arabic translation (data/translations/claude.json).

Checks:
  1. structure  - every ayah in the requested range is present; brackets balance;
                  no Arabic script in the English; 'God' never used for Allah.
  2. notes      - every Arabic phrase quoted in claude-notes.json occurs in that ayah
                  (words from other ayat go in transliteration, not Arabic script).
  3. divergence - content-word overlap with Saheeh, Khattab, Pickthall, Arberry.
                  An ayah is flagged when its best overlap with any of the four is
                  below --threshold, and every content word found in none of the
                  four nor the word-by-word gloss is listed for review.

Usage: python3 scripts/check_translation.py [--range 1:1-2:40] [--threshold 0.45]
Flags are review prompts, not errors: a flagged ayah needs either a revision or a note.
"""
import argparse, json, re, unicodedata
from pathlib import Path

R = Path(__file__).resolve().parent.parent
TR = R / "data" / "translations"

STOP = set("""a an the and or but nor so yet of to in on at by for from with into upon over
under about as than then when whenever while if that this these those it its is are was were be been
being am do does did done have has had having will would shall should can could may might must not no
none all every each some any who whom whose which what where how why there here they them their
theirs he him his she her you your yours we us our i me my mine one ones only also even very just
indeed truly surely o said say says unto thee thou thy ye hath doth""".split())


def words(s):
    s = re.sub(r"[\[\]˹˺()]", " ", s.lower())
    out = []
    for w in re.findall(r"[a-zāīūḥṣḍṭẓʿʾ'-]+", s):
        w = w.strip("'-")
        if len(w) < 3 or w in STOP:
            continue
        for suf in ("ings", "ing", "ies", "ied", "ed", "es", "s"):
            if w.endswith(suf) and len(w) - len(suf) >= 3:
                w = w[: -len(suf)]
                break
        out.append(w)
    return set(out)


def norm_ar(x):
    x = "".join(c for c in unicodedata.normalize("NFD", x) if not unicodedata.combining(c))
    x = re.sub("[ۖ-ۭـࣰ-ࣿ]", "", x)
    x = re.sub(r" ا(?= |$)", "ا", x.strip())  # rejoin detached tanwin alif once marks are gone
    x = re.sub("[ٱأإآ]", "ا", x).replace("ى", "ي").replace("ة", "ه")
    return re.sub(r"\s+", " ", x)


def key(r):
    return tuple(map(int, r.split(":")))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--range", default=None, help="e.g. 1:1-2:40 (default: every ayah in claude.json)")
    ap.add_argument("--threshold", type=float, default=0.45)
    a = ap.parse_args()

    quran = json.load(open(R / "data" / "arabic" / "quran.json"))
    arabic = {f'{s["number"]}:{y["ayah"]}': y["text"] for s in quran["surahs"] for y in s["ayahs"]}
    mine = json.load(open(TR / "claude.json"))["ayahs"]
    notes = json.load(open(TR / "claude-notes.json"))["notes"] if (TR / "claude-notes.json").exists() else {}
    four = {t: json.load(open(TR / f"{t}.json"))["ayahs"] for t in ("saheeh", "khattab", "pickthall", "arberry")}
    wbw = json.load(open(TR / "word-by-word.json"))["words"]

    order = sorted(arabic, key=key)
    if a.range:
        lo, hi = (key(x) for x in a.range.split("-"))
        want = [r for r in order if lo <= key(r) <= hi]
    else:
        want = sorted(mine, key=key)

    problems = []
    missing = [r for r in want if r not in mine]
    if missing:
        problems.append(f"missing {len(missing)} ayat: {missing[:10]}")
    for r in want:
        t = mine.get(r, "")
        if t.count("[") != t.count("]"):
            problems.append(f"{r}: unbalanced brackets")
        if re.search(r"[؀-ۿ]", t):
            problems.append(f"{r}: Arabic script in English")
        if re.search(r"\bGod\b", t):
            problems.append(f"{r}: 'God' used; style guide says Allah")
    for r, n in notes.items():
        for frag in re.findall(r"[؀-ۿࣰ-ࣿ][؀-ۿࣰ-ࣿ ]*[؀-ۿࣰ-ࣿ]", n):
            if norm_ar(frag) not in norm_ar(arabic[r]):
                problems.append(f"{r}: note quotes Arabic not found in the ayah: {frag}")

    print(f"Checked {len(want)} ayat, {len(notes)} notes.")
    print("STRUCTURE/NOTES:", "ok" if not problems else "")
    for p in problems:
        print("  -", p)

    flagged = []
    for r in want:
        if r not in mine:
            continue
        m = words(mine[r])
        if not m:
            continue
        scores = {t: len(m & words(four[t][r])) / len(m) for t in four}
        gloss = set()
        for i in range(1, 300):
            g = wbw.get(f"{r}:{i}")
            if g is None:
                break
            gloss |= words(g)
        pool = gloss.union(*(words(four[t][r]) for t in four))
        unique = sorted(m - pool)
        best = max(scores.values())
        if best < a.threshold or unique:
            flagged.append((r, best, scores, unique))

    print(f"\nDIVERGENCE (best overlap < {a.threshold}, or words found in none of the four nor the gloss): {len(flagged)} ayat")
    for r, best, scores, unique in flagged:
        s = " ".join(f"{t[:2]}={v:.2f}" for t, v in scores.items())
        flag = "LOW " if best < a.threshold else "    "
        note = " [noted]" if r in notes else ""
        print(f"  {flag}{r:6} {s}  unique: {', '.join(unique) or '-'}{note}")


if __name__ == "__main__":
    main()
