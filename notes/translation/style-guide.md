# Close-to-the-Arabic translation: style guide

This is an AI rendering of the Quran into English, made from the Arabic text in `data/arabic/quran.json` (Ḥafs). It aims to stay as close to the Arabic as English allows. It is a reading aid, not scholarship, and it is not an authority. Wherever a verse can be read two ways, a note says so.

Output files:
- `data/translations/claude.json` has the same schema as the other translations.
- `data/translations/claude-notes.json` holds the notes, keyed `"s:a"`.

## Sources, in order of authority

1. **The Arabic text.** It is the only source.
2. **QAC morphology** (`data/morphology/words.jsonl`) for the root, form and grammar of every word.
3. **The word-by-word gloss** (`data/translations/word-by-word.json`) as the lowest-bias check on each word.
4. **The four sentence translations** (Saheeh, Khattab, Pickthall, Arberry). These are a check, never a source.

## The four-translation rule (the owner's rule)

Every ayah is compared against all four translations.

- **If my meaning differs from all four,** I either revise it or keep it with a note giving the Arabic reason. Wording that differs is fine; meaning that differs needs a reason. Example: in 2:2 the Arabic has ذَٰلِكَ, "that". Three of the four write "This", so the note explains the choice.
- **If the Arabic allows two readings and all four agree on one,** I follow the four and note the other reading. Example: in 2:34, كَانَ can mean "was" or "became". All four say "became", so the rendering follows them and the note gives "was".
- `scripts/check_translation.py` runs the overlap check and lists the ayat to review.

## Rendering rules

1. **Follow the Arabic order** where English allows. Keep fronting that carries meaning. For example, إِيَّاكَ نَعۡبُدُ is "You [alone] we worship", not "We worship You alone".
2. **Square brackets** mark words English needs that the Arabic does not have. Keep them few. Never use brackets to add interpretation: no "[O Muhammad]", no "[in Paradise]", no "[of prayer]". If the text doesn't say who is addressed, neither does the rendering. A note may say so.
   - **Keep the picture** (the owner's rule, 2026-12-21). Render the root's concrete image ("guard", "shield") rather than a translator's conclusion about it ("mindful", "pious", "God-fearing"). Never supply an object, a reason or an addressee the Arabic leaves open; the reader should be able to reach their own conclusion. Where the four translations each pick a different conclusion, a note names them. Model: [studies/taqwa.md](studies/taqwa.md).
3. **Emphasis particles stay.** إِنَّ is "Indeed". أَلَآ is "Truly". لَ before a verb or noun is "surely". The repeated pronoun هُمُ / أَنتَ is kept ("those — they are the successful"; "You — You are the Knowing").
4. **Keep number where English can bear it.** ظُلُمَٰت is "darknesses". The dual is not forced into English; a note marks it where it matters (2:35-36).
5. **Passives stay passive.** When the Arabic names no agent, neither does the rendering. In 1:7, ٱلۡمَغۡضُوبِ عَلَيۡهِمۡ is "those anger is upon", not "those You are angry with". The English must also keep who is on the receiving end: "those under anger" was dropped (2026-12-22) because it can be heard as "angry people".
6. **Name and pronouns.** Use "Allah" (the owner's usage), "your Lord" for رَبّ, and capitalized He/Him/You for God.
7. **Plain modern English.** No thee or thou.
8. **One Arabic word, one English word.** Each key root keeps one rendering everywhere; see `glossary.md`. If the English changes, the reader should be able to trust that the Arabic changed.
9. **Notes** are one to three sentences long. They name the Arabic, say what is open, and say what the four translations did. Tradition (tafsīr, hadith, qirāʾāt) may be mentioned only when labelled as tradition.
10. **Disconnected letters** (الٓمٓ) are transliterated with no gloss: "Alif. Lām. Mīm."

## Process for the full run (after the pilot is approved)

1. Extend the glossary to every key root before translating. The owner reviews it.
2. Translate surah by surah, in batches. Each batch gets: the Arabic, the morphology, the word-by-word gloss, the four translations, this guide and the glossary.
3. Run `scripts/check_translation.py` on each batch, review every flagged ayah, then commit and push the batch.
