# Halakhic Letter (4QMMT): how our composite text was made

Output: `src/data/dss/composites/halakhic-letter.json` (34 units, 104 verses).
Companion: our manuscript-by-manuscript translation in `src/data/ancient/translations/halakhic-letter.json`.

## 1. What this is, and what it is not

The Halakhic Letter survives in six damaged copies from Qumran Cave 4: 4Q394, 4Q395, 4Q396, 4Q397, 4Q398 and 4Q399. No single copy has the whole letter. A "composite" puts the surviving pieces in one reading order, so that the letter can be read as one text.

**This composite was made independently of Elisha Qimron's composite text.** In *Qimron v. Shanks* (2000) the Supreme Court of Israel held that Qimron's reconstructed composite was protected by copyright. What it protected was his own contribution: the letters and words he restored, and his editorial choices in arranging the fragments. The ancient words on the leather are not anyone's property. So we built our own composite in the following way:

- We used **only the letters actually visible on the fragments**. Every letter that the modern editors restored (everything inside square brackets in the transcription) was removed before any comparison was made.
- Overlaps between the copies were found by **computer matching of the visible letters** (section 3), not by following an edition.
- The order of the pieces was decided **from that overlap evidence, and from the internal logic of the letter where there is no overlap**. Every decision is written down in section 4.
- We use **our own unit names** (Part 1: the calendar; Rulings 1–20; Part 3: the closing words). We do not use Qimron's section letters (A/B/C) or his line numbers, and our ruling numbers do not correspond to his.
- Gaps stay gaps. Words lost in every copy are shown as `[…]`. We did not fill them from any edition, and not even from the Bible.

Where our order agrees with the order other scholars have proposed, that is because the physical and textual evidence points the same way. It is not because we copied it. The sequence of an ancient text is a fact about the text.

**Recommendation:** this document and the composite were prepared carefully to avoid using protected material, but they are not legal advice. Before any commercial use (paid products, print editions, licensing), have the composite and this method reviewed by a lawyer familiar with Israeli and US copyright law.

## 2. Sources and ground rules

- Hebrew: Martin Abegg's transcription of all six copies (as supplied in our working files). The transcription marks editors' restorations with `[ ]`. We discarded those.
- Our transcription rules (applied by the script):
  - `[ … ]` = modern restoration → **removed, treated as a gap**. If a line's first bracket is `]`, the line begins inside a restoration carried over from the line before or from a broken edge, so everything before that `]` is removed too.
  - `ε` (blank, broken edge) → gap.
  - `{{ … }}` = letters the ancient scribe erased → removed.
  - `(^ … ^)` = letters the scribe added above the line → kept.
  - `(# … #)`, `#`, `?` = damaged or uncertain letters → kept, with the marks removed.
  - Final letter forms (ך ם ן ף ץ) are made equal to their normal forms. Spaces and word-split marks are removed.
- English conventions: those of our other Dead Sea Scrolls translations (see `docs/ancient-writings.md` and the translation brief). The English was reused from our own manuscript-by-manuscript translation wherever the passage is the same, and made stricter where that translation had kept short restorations.
- One exception to "no filling": we complete a **word that is partly visible**, such as "sanc[tuary]" or "le[pers]", in brackets. We also complete a **date or formula that the calendar's own arithmetic fixes**. We do not supply missing whole words, even short ones.

## 3. Finding the overlaps

Script: `overlaps.py` (kept in the working scratch folder `mmt/`, together with its output `overlaps_report.txt`). It does two tests:

1. **Exact runs.** It turns each fragment into runs of visible letters, broken at every gap, and finds every run of **8 or more letters** shared by two different manuscripts. It also runs a second pass that ignores the vowel-letters ו and י and the letters א and ה, to catch spelling differences.
2. **In-order alignment.** For every pair of fragments from different copies, it lists all matching runs of 4+ letters that occur **in the same order** in both. A real overlap gives several matches in sequence. A shared stock phrase ("we consider that", "and also concerning") gives only one.

Each hit was then checked by hand against context. Stock phrases were rejected as overlaps. The examples are "we consider that" (4Q394 3–7 ii 16 / 4Q396 i 3), "we say" (4Q394 8 iv 5 / 4Q396 iv 2), "some of our words" (4Q394 3–7 i 4 / 4Q398 14–17 ii 6, where the opening heading and the closing words use the same phrase) and "end of days" (4Q397 14–21 13 / 4Q398 11–13 4).

### Overlaps accepted (joins)

| # | Copies joined | Evidence | Strength |
|---|---|---|---|
| J1 | 4Q394 3–7 i 13–19 + 3–7 ii 1–2 = 4Q395 1 5–12 | 15-letter exact run (heifer ruling), 9-letter run, 4 in-order runs (36 letters) | certain |
| J2 | 4Q394 3–7 ii 13–19 = 4Q397 3 1–5 | "all the matters", "camp … and outside it", "the place that" → "from all the tribes", in order | probable (short runs, matched by content and sequence) |
| J3 | 4Q397 1–2 3 = 4Q398 1–3 1–2 | "the clean" + "carcass" + "carries", in order | probable |
| J4 | 4Q394 8 iii 7–8 = 4Q396 1–2 i 3–4 | "the fetus", "the matter is written" (8 letters), in order | certain |
| J5 | 4Q394 8 iii 9–18 = 4Q396 1–2 i 5–6 = 4Q397 5 1–6 | Ammonite/Moabite → mamzer → "cut off … who enter" → "assembly" → "one bone" → "we consider" → "merge them" (10 letters) → "some of the people" → "mixing", interlocking across three copies | certain for the sequence, probable for single phrases |
| J6 | 4Q394 8 iii 19 – 8 iv 16 = 4Q396 1–2 ii 1 – iii 6 | 14 in-order runs, 151 letters; longest 24 letters | certain |
| J7 | 4Q396 1–2 ii 8 – iv 11 = 4Q397 6–13 1–15 | 7 + 11 in-order runs (37 + 71 letters); exact runs of 9 and 8 | certain |
| J8 | 4Q397 14–21 9–14 = 4Q398 14–17 i 1–8 | 8 in-order runs, 42 letters (from "we give" to "your soul") | certain |
| J9 | 4Q398 14–17 ii 1–8 = 4Q399 1 i 9 – ii 5 | 6 in-order runs, 36 letters; 8-letter exact run | certain |

Joins J4–J7 chain together into one continuous block, from the fetus ruling to the priests' intermarriage (Rulings 11–20). J1 and J2 chain with 4Q394 3–7 into one block for Rulings 1–9. J8 and J9 belong to the closing exhortation.

### Near-misses not used as joins

- 4Q397 14–21 16 (`…ות ש`, `…מי`) and 4Q398 11–13 1 ("blessings … in the days of Solomon"). The letters fit, but there are too few of them. We use this only as ordering evidence.
- 4Q397 1–2 (hides, handles of vessels) and 4Q394 3–7 ii 2–3 (hides of cattle, vessels). The topic is related, but the visible letters do not overlap. We keep these as two rulings (6 and 7) and note the possibility.

## 4. Ordering decisions

Physical facts used: lines on the same fragment and column are in a fixed order. When a fragment carries two neighbouring columns (for example 4Q394 3–7 i and ii, 4Q396 1–2 i–iv, 4Q398 14–17 i and ii), its columns are in a fixed order. The fragment and column numbers in the catalogue references are only used to identify pieces, not as evidence of order. Each decision below is numbered.

**D1. The calendar comes first.** 4Q394 3–7 i has the end of a 364-day calendar (lines 1–3) and then, in the same column, "These are some of our words …" (line 4). So in 4Q394 the calendar came directly before the rulings. The five calendar columns of 4Q394 1–2 go before 3–7 i in column order (their dates run in sequence). *Uncertainty:* many scholars doubt that the calendar was part of the original letter rather than a separate text copied before it in 4Q394 only. No other copy preserves it.

**D2. Rulings 1–5 follow the heading** in the order they stand in 4Q394 3–7 i, which is one column. 4Q395 1 runs parallel to it line by line (J1) and adds words.

**D3. Ruling 5 runs across the column break** to 4Q394 3–7 ii 1. 4Q395 bridges it ("For the sons of" → "Aaron ought" → "ought").

**D4. Ruling 6 (hides of cattle)** follows in 4Q394 3–7 ii 2–4, the same column.

**D5. Ruling 7 (hides and carcasses; 4Q397 1–2 + 4Q398 1–3) is placed in the gap at 4Q394 3–7 ii 5–12.** This is a judgment from the topic, which continues Ruling 6's hides and vessels. Its exact position is uncertain.

**D6. Rulings 8–9** follow in 4Q394 3–7 ii 13–19, the same column, joined to 4Q397 3 (J2). 4Q397 3's last line ("from all the tribes") continues after 4Q394's last words ("the place that").

**D7. Ruling 10 (4Q396 1–2 i 1–2) follows Ruling 9.** No overlap links them. The reason is the topic (where and when animals may be slaughtered), and the fact that in 4Q396 these lines come directly before the fetus ruling. *Uncertain.*

**D8. Rulings 11–20 form one continuous block** fixed by joins J4–J7, which run across four columns of 4Q396 and two of 4Q394 8. That this block follows Rulings 1–10 is a judgment: no overlap connects 4Q394 3–7 to 4Q394 8. The judgment rests on the letter's logic (temple sacrifice and the camp first, then who may enter and impurity), and on 4Q396 col. i, where Ruling 10 leads straight into Ruling 11.

**D9. "The women, violence and fornication" (4Q397 14–21 1–5) follows Ruling 20.** The reason is the theme (fornication, mixing). The same fragment then moves on to the separation passage and the address to "you". *Uncertain:* what came between the end of 4Q396 and this fragment is lost.

**D10. The separation passage and "the books of Moses …" follow in 4Q397 14–21's own line order**, confirmed by J8 with 4Q398 14–17 i.

**D11. 4Q398 11–13 (blessings and curses in Israel's history) comes after 4Q398 14–17 i and before 14–17 ii.** Evidence: in 4Q397 14–21 the Deuteronomy quotation (lines 13–14) is followed by "Moses and in the b[ook …] that […] will come" and "[bless]ings … days" (lines 15–16). This matches the start of 4Q398 11–13. 4Q398 11–13 ends with the kings who "feared … [and] were delivered from troubles". That leads into 14–17 ii 1–2, "[forgiv]en of iniquities. Remember David … delivered from many troubles".

**D12. The closing words** are 4Q398 14–17 ii in line order, joined to 4Q399 (J9). The letter ends with "for your good and for Israel", followed in 4Q398 by blank leather.

**D13. Unplaced fragments** go in a final unit, in manuscript order (4Q394 9; 4Q397 4, 22, 23; 4Q398 4, 5, 7). Their possible homes are noted but not acted on.

## 5. Choosing between copies; variants

Where copies overlap, the composite follows the better-preserved wording at each point. Each word is taken from whichever copy shows it. Every unit's `variants` list records which copy supplies which words, and every real textual difference. The main ones:

- 4Q395 first left out "heifer" and added it above the line (Ruling 5).
- 4Q396 corrected "in the time" to "from the time" (Ruling 18).
- Ruling 20: "from what is written" (4Q396) vs "as it is written" (4Q397). There are also two different verb forms for "let it breed".
- Closing words: 4Q399 is shorter than 4Q398. It lacks "and for your people", "some of" (our words) and "and good". It has a different word order in "we have written to you". It has the singular "evil thought" (4Q398 first wrote the plural, then erased one letter to make it singular).
- Many spelling differences (אף/אפ, ראוי/ראואי, קללה/קללא, final mem written as medial in 4Q394 8 iv). These are noted where they occur.

## 6. What is uncertain

1. Whether the calendar (Part 1) belongs to the letter at all (D1).
2. The placement of Ruling 7 (D5) and Ruling 10 (D7), and the link between the 4Q394 3–7 block and the 4Q394 8 block (D8).
3. What stood between Ruling 20 and the women passage (D9). Several rulings may be lost there, and also in the gap at 4Q394 3–7 ii 5–12.
4. Probable rather than certain joins: J2, J3 and single phrases within J5. One example is "from all mixing of [the] man", which joins 4Q397 5:6 to 4Q394 8 iii 18.
5. Lost negatives. In three places the sense needs a "not" that no copy preserves: Ruling 18 (the lepers), Ruling 20 (mixed fabric) and the separation passage ("[no] unfaithfulness … found in our hand"). Following our rule, the negative is **not** supplied, and a variant note says so. Readers should not take these lines as positive statements.
6. Single-letter readings such as "a pl[ague]" (Ruling 18) and "Jeroboam" are our readings of damaged letters.
7. Partly visible words completed in brackets are our own completions. Several will match the editions, because the remaining letters allow only one word.

## 7. Reproducing the work

From the scratch folder: `python3 -I mmt/overlaps.py src_texts/halakhic-letter.txt 8 --chains` prints both tests. `mmt/build_composite.py <out.json>` writes the composite JSON. The scratch folder is temporary. If the method needs to be re-run later, copy both scripts into the repository (for example under `scripts/dss/`).
