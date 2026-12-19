#!/usr/bin/env python3
"""Rebuild every derived file from data/json/<slug>.json (the source of truth).

    python3 scripts/build.py            # rebuild data/all.json, data/index.json, CSV, Markdown
    python3 scripts/build.py --check    # validate only; exit 1 on any problem
"""
import csv, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ORDER = ["1-enoch", "jubilees", "community-rule", "damascus-document", "thanksgiving-hymns", "war-scroll", "habakkuk-pesher",
         "temple-scroll", "melchizedek-scroll", "genesis-apocryphon", "halakhic-letter", "copper-scroll",
         "songs-of-the-sabbath-sacrifice", "rule-of-the-congregation", "messianic-apocalypse", "son-of-god-text",
         "florilegium", "testimonia", "nahum-pesher", "book-of-giants"]
REQUIRED = ["slug", "title", "abbreviation", "category", "unit", "original_language", "translator",
            "translation_year", "license", "source", "description", "chapters"]


def load():
    books = []
    for slug in ORDER:
        book = json.loads((ROOT / "data/json" / f"{slug}.json").read_text(encoding="utf-8"))
        for key in REQUIRED:
            if key not in book:
                raise SystemExit(f"{slug}: missing field {key}")
        if book["slug"] != slug:
            raise SystemExit(f"{slug}: slug mismatch")
        for ci, chapter in enumerate(book["chapters"], 1):
            if not chapter:
                raise SystemExit(f"{slug} {ci}: empty chapter")
            for vi, verse in enumerate(chapter, 1):
                if not isinstance(verse, str) or not verse.strip() or verse != verse.strip():
                    raise SystemExit(f"{slug} {ci}:{vi}: empty or untrimmed verse")
        books.append(book)
    return books


def main():
    books = load()
    if "--check" in sys.argv:
        print("ok:", ", ".join(f"{b['slug']} ({len(b['chapters'])})" for b in books))
        return
    (ROOT / "data/all.json").write_text(json.dumps({b["slug"]: b for b in books}, ensure_ascii=False), encoding="utf-8")
    index = []
    for b in books:
        meta = {k: v for k, v in b.items() if k != "chapters"}
        meta["chapter_count"] = len(b["chapters"])
        meta["verse_count"] = sum(len(c) for c in b["chapters"])
        meta["word_count"] = sum(len(v.split()) for c in b["chapters"] for v in c)
        index.append(meta)
    (ROOT / "data/index.json").write_text(json.dumps(index, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    with open(ROOT / "data/csv/verses.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["book", "chapter", "verse", "text"])
        for b in books:
            for ci, chapter in enumerate(b["chapters"], 1):
                for vi, verse in enumerate(chapter, 1):
                    w.writerow([b["slug"], ci, vi, verse])
    for b in books:
        unit = b["unit"].capitalize()
        lines = [f"# {b['title']} ({b['abbreviation']}) in English", "", b["description"], "",
                 f"- **Translation:** {b['translator']}, {b['translation_year']}",
                 f"- **License:** {b['license']}",
                 f"- **Original language:** {b['original_language']}",
                 f"- **Source:** {b['source']}", ""]
        if b.get("notes"):
            lines += [b["notes"], ""]
        for ci, chapter in enumerate(b["chapters"], 1):
            lines += [f"## {b['title']} {unit} {ci}", ""]
            lines += [f"**{vi}** {verse}  " for vi, verse in enumerate(chapter, 1)]
            lines.append("")
        (ROOT / "text" / f"{b['slug']}.md").write_text("\n".join(lines), encoding="utf-8")
    for row in index:
        print(f"{row['slug']}: {row['chapter_count']} {row['unit']}s, {row['verse_count']} verses, {row['word_count']} words")


if __name__ == "__main__":
    main()
