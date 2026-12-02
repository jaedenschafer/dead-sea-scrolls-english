# Dead Sea Scrolls in English: free, open texts (JSON, CSV, Markdown)

Free English texts of writings found among the **Dead Sea Scrolls**, ready to drop into an app, a website, a study tool or a research project. No sign-up, no API key, no scraping.

**129,000 words · 7 books · 249 chapters · 3,278 verses · JSON, CSV and Markdown**

Maintained by [Learn of Christ](https://learnofchrist.com), a free Bible study site. Read every text online at **[learnofchrist.com/ancient-writings](https://learnofchrist.com/ancient-writings)**.

## Why this exists

The Dead Sea Scrolls are roughly 2,000 years old, but the English translations most people read are modern and under copyright, so you can't ship them in your own project. This repository collects English texts that you **can** use: two public-domain translations, and five new translations released under an open license.

## What's inside

| Text | Also called | Size | English text | License | Read |
|---|---|---|---|---|---|
| **1 Enoch** | Book of Enoch | 108 chapters | R. H. Charles, 1913 | Public domain | [JSON](data/json/1-enoch.json) · [Markdown](text/1-enoch.md) · [Online](https://learnofchrist.com/ancient-writings/1-enoch) |
| **Jubilees** | Little Genesis | 50 chapters | R. H. Charles, 1913 | Public domain | [JSON](data/json/jubilees.json) · [Markdown](text/jubilees.md) · [Online](https://learnofchrist.com/ancient-writings/jubilees) |
| **Community Rule** | 1QS, Manual of Discipline | 11 columns | Learn of Christ, 2026 | CC BY 4.0 | [JSON](data/json/community-rule.json) · [Markdown](text/community-rule.md) · [Online](https://learnofchrist.com/ancient-writings/community-rule) |
| **Damascus Document** | CD, Zadokite Fragments | 20 pages | Learn of Christ, 2026 | CC BY 4.0 | [JSON](data/json/damascus-document.json) · [Markdown](text/damascus-document.md) · [Online](https://learnofchrist.com/ancient-writings/damascus-document) |
| **Thanksgiving Hymns** | 1QHa, Hodayot | 28 columns | Learn of Christ, 2026 | CC BY 4.0 | [JSON](data/json/thanksgiving-hymns.json) · [Markdown](text/thanksgiving-hymns.md) · [Online](https://learnofchrist.com/ancient-writings/thanksgiving-hymns) |
| **War Scroll** | 1QM, War of the Sons of Light | 19 columns | Learn of Christ, 2026 | CC BY 4.0 | [JSON](data/json/war-scroll.json) · [Markdown](text/war-scroll.md) · [Online](https://learnofchrist.com/ancient-writings/war-scroll) |
| **Habakkuk Pesher** | 1QpHab, Habakkuk Commentary | 13 columns | Learn of Christ, 2026 | CC BY 4.0 | [JSON](data/json/habakkuk-pesher.json) · [Markdown](text/habakkuk-pesher.md) · [Online](https://learnofchrist.com/ancient-writings/habakkuk-pesher) |

Also included: [31 cross-references](cross-references/bible-to-scrolls.json) from Bible verses to these texts (Jude 14 → 1 Enoch 1:9, Isaiah 40:3 → Community Rule 8:7, and so on).

And [nine variant notes](variants/bible-variants.json): places where a Dead Sea Scroll reads differently from the traditional Hebrew Bible text, such as the missing line of Psalm 145 and "sons of God" in Deuteronomy 32:8.

## Read this before you rely on it

- **The five Learn of Christ translations were made with AI assistance** (Anthropic's Claude, working from the Hebrew) **and have not yet been reviewed by a Hebrew scholar.** They are careful, readable working translations, not a critical edition. Passages where the Hebrew is disputed are listed in [docs/TRANSLATION-NOTES.md](docs/TRANSLATION-NOTES.md). Corrections are welcome: [open an issue](../../issues/new/choose).
- **Verse numbers in those five texts are our own.** One chapter is one column (or page) of the manuscript, and verses are sense units. They are not the column:line references scholars cite.
- **1 Enoch and Jubilees are translated from the Ethiopic**, the only language in which the complete books survive, not from the Qumran fragments.
- **These writings are not part of the Bible** most readers use. They are historical background: what many Jews were reading in the centuries around the life of Jesus.

## Quick start

Grab one file:

```bash
curl -O https://raw.githubusercontent.com/jaedenschafer/dead-sea-scrolls-english/main/data/all.json
```

JavaScript:

```js
const res = await fetch(
  'https://raw.githubusercontent.com/jaedenschafer/dead-sea-scrolls-english/main/data/json/1-enoch.json'
);
const book = await res.json();
console.log(book.chapters[0][8]); // 1 Enoch 1:9, the verse Jude quotes
```

Python:

```python
import json, urllib.request

url = "https://raw.githubusercontent.com/jaedenschafer/dead-sea-scrolls-english/main/data/json/community-rule.json"
book = json.load(urllib.request.urlopen(url))
for number, verse in enumerate(book["chapters"][2], start=1):  # column 3
    print(number, verse)
```

## Files

```
data/
  index.json            metadata for every book (no text): titles, counts, licenses
  all.json              every book in one file, keyed by slug
  json/<slug>.json      one book: metadata + chapters[chapter][verse]
  csv/verses.csv        book,chapter,verse,text (one row per verse)
text/<slug>.md          readable Markdown, one heading per chapter
cross-references/
  bible-to-scrolls.json Bible verse -> scroll passage
variants/
  bible-variants.json   where a scroll differs from the traditional Hebrew text
docs/                   sources, translation notes, data format
scripts/build.py        rebuilds everything from data/json
```

### Book format

```json
{
  "slug": "community-rule",
  "title": "Community Rule",
  "abbreviation": "1QS",
  "category": "qumran-sectarian",
  "unit": "column",
  "original_language": "Hebrew",
  "translator": "Learn of Christ",
  "translation_year": 2026,
  "license": "CC BY 4.0",
  "source": "Scroll 1QS, Qumran Cave 1",
  "description": "…",
  "notes": "…",
  "read_online": "https://learnofchrist.com/ancient-writings/community-rule",
  "chapters": [["verse 1", "verse 2"], ["…"]]
}
```

`chapters` is zero-indexed: chapter 3, verse 13 is `chapters[2][12]`. Full details in [docs/FORMAT.md](docs/FORMAT.md).

### Brackets

| Mark | Meaning |
|---|---|
| `[word]` | Restored where the manuscript is damaged (in Charles's texts: the translator's own bracket) |
| `wo[rd]` | Part of the word survives |
| `[…]` | Text is lost |
| `“…”` in the Habakkuk Pesher | The words of Habakkuk being explained |

## License and credit

- **1 Enoch and Jubilees:** public domain. Use them however you like.
- **Community Rule, Damascus Document, Thanksgiving Hymns, War Scroll, Habakkuk Pesher, the cross-references, and this repository's documentation and scripts:** [Creative Commons Attribution 4.0](LICENSE.md). Free for any use, including commercial apps, as long as you give credit.

A credit line like this is enough:

> Dead Sea Scrolls translation by [Learn of Christ](https://learnofchrist.com/ancient-writings), CC BY 4.0.

How the Hebrew was read, and what that means for licensing, is explained in [docs/SOURCES.md](docs/SOURCES.md).

## Roadmap

- More variant readings for Bible passages
- Testaments of the Twelve Patriarchs
- Scholarly review of the five new translations

## Contributing

Found a mistranslation, a typo or a broken verse split? See [CONTRIBUTING.md](CONTRIBUTING.md). Hebrew readers are especially welcome.

## FAQ

**Are the Dead Sea Scrolls copyrighted?** The ancient texts are not. Modern English translations of them usually are, which is why this repository exists.

**Is this the complete Dead Sea Scrolls?** No. The scrolls include around 900 manuscripts, most of them fragments and many of them copies of biblical books. This is a growing set of the best-preserved non-biblical texts.

**Can I use this in a commercial app?** Yes. Credit Learn of Christ for the five CC BY texts.

**Where can I just read them?** At [learnofchrist.com/ancient-writings](https://learnofchrist.com/ancient-writings).

---

Keywords: Dead Sea Scrolls English translation, Dead Sea Scrolls JSON, Dead Sea Scrolls dataset, Qumran texts, Book of Enoch JSON, 1 Enoch public domain, Book of Jubilees text, Community Rule 1QS, Damascus Document, Thanksgiving Hymns Hodayot 1QHa, War Scroll 1QM, Habakkuk Pesher, pseudepigrapha open data, Second Temple Judaism, Bible study app data.
