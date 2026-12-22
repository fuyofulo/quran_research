# A close-to-the-Arabic translation (AI rendering)

This is an English rendering of the Quran made directly from the Arabic, keeping as close to it as English allows. It is meant to sit beside Saheeh and Khattab as a third reading. It is **not** a scholarly translation: treat it as a reading aid, and trust the Arabic over it.

| File | What it is |
|---|---|
| `data/translations/claude.json` | The rendering. Same schema as the other translations (`ayahs` keyed `"s:a"`). |
| `data/translations/claude-notes.json` | Short notes on ayat that can be read two ways, or where the rendering departs from the four. |
| `notes/translation/style-guide.md` | The rules, including the four-translation rule. |
| `notes/translation/glossary.md` | One English word for each key Arabic word. |
| `notes/translation/studies/` | Studies: longer explanations of a word or an ayah, such as why a key word is rendered as it is and what the four translations do instead. Each has front matter (`title`, `summary`, `ayat`). They are reading material about the Quran only: decisions, rules, wording history and other working notes go in this README or the style guide, never in a study. Ponder shows them in its Studies section and links them from those ayat. |
| `scripts/check_translation.py` | Structure, note and divergence checks against the four translations. |

## Status

**Pilot (2026-12-21): al-Fātiḥa (1:1–7) and al-Baqara 2:1–40, 47 ayat, 25 notes.** It is waiting for review before the full run.

The checker ran `python3 scripts/check_translation.py --range 1:1-2:40`:

- **Structure and notes: clean.** All 47 ayat are present, the brackets balance, and every Arabic phrase quoted in a note occurs in its ayah.
- **Divergence: no ayah departs in meaning from all four translations.** Only one ayah falls below the 0.45 overlap threshold: 2:1, the letters *Alif Lām Mīm*, where the low score comes from transliteration. 23 ayat use a word that none of the four uses. Each of those is either a glossary choice or plain wording:
  - Glossary choices: *All-Merciful / Ever-Merciful*, *guard themselves*, *successor*, *Ever-Turning*, *the defiant*, *hold in awe*, *enjoyment*, *darknesses*, *structure*.
  - Plain wording: *mute*, *try*, *show*, *among*.

Where the rendering knowingly differs from three or four of the translations, a note gives the Arabic reason. Those ayat are 1:7, 2:2, 2:22, 2:26, 2:30 and 2:37. Where the Arabic allows two readings and all four agree on one, the rendering follows the four and notes the other: 2:2, 2:10, 2:23 and 2:34.

## Open decisions

None right now.

## Decided

- **2026-12-21: keep the picture.** *Ittaqā* is "guard" everywhere, including "guard yourselves [against] Allah". The reason: "We should stick to the literal translation as much as we can because that's the only way we will keep the picture. Then we can ponder upon it and we can come to conclusions, like these translations have come to a conclusion themselves, picking their own object and shield." This applies to the whole translation: where the Arabic leaves something open, the rendering leaves it open too, and a note gives the readings. See [studies/taqwa.md](studies/taqwa.md).

- **2026-12-21: batches, read as they come.** The Quran is to be read chunk by chunk as the translation grows, not all at once: "The ultimate goal is for me to read, understand, and ponder over things."
- **In Ponder as "Literal",** a third option beside Khattab and Saheeh. Ayat not yet translated fall back to Saheeh, with a muted line saying so. The notes show under each ayah. To update Ponder after a batch, copy `claude.json` and `claude-notes.json` into ponder's `data/raw/`, then run `node scripts/build-quran.mjs`.
