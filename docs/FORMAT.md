# Data format

All files are UTF-8. `data/json/<slug>.json` is the source of truth; every
other data file is generated from it by `python3 scripts/build.py`.

## Book object

| Field | Type | Meaning |
|---|---|---|
| `slug` | string | Stable identifier, also the file name |
| `title` | string | Display title |
| `abbreviation` | string | Standard abbreviation (1En, Jub, 1QS, CD, 1QM, 1QpHab) |
| `category` | string | `pseudepigrapha` or `qumran-sectarian` |
| `unit` | string | What a chapter is: `chapter`, `column` or `page` |
| `original_language` | string | Language of composition |
| `translator` | string | Who made the English text |
| `translation_year` | number | Year of the translation |
| `license` | string | `Public domain` or `CC BY 4.0` |
| `source` | string | Edition or manuscript translated |
| `qumran` | string | What was found at Qumran |
| `description` | string | One or two sentences about the text |
| `notes` | string | Editorial notes for this text |
| `read_online` | string | URL of the reader page |
| `chapters` | string[][] | `chapters[chapter - 1][verse - 1]` |

## Other files

- `data/index.json`: array of book objects without `chapters`, plus
  `chapter_count`, `verse_count` and `word_count`.
- `data/all.json`: object keyed by slug, each value a full book object.
- `data/csv/verses.csv`: columns `book,chapter,verse,text`, RFC 4180 quoting.
- `cross-references/bible-to-scrolls.json`: array of
  `{bible_book, bible_chapter, bible_verse, anchor, target_book, target_chapter, target_verse, target_label}`.
  `bible_book` is a lowercase slug (`jude`, `2-peter`); `anchor` is the word
  in the King James text the reference hangs on.

## Stability

Slugs and the shape of the book object will not change without a major
version. Verse splits in the four new translations may still be refined; pin
to a release tag if you need them frozen.
