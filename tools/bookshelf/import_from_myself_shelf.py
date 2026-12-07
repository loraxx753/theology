#!/usr/bin/env python3
"""One-shot: import theological sources from myself/repo/shelf.md into bookshelf/entries."""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ENTRIES = ROOT / "bookshelf" / "entries"
SOURCE = "myself/repo/shelf.md"
ADDED = "2026-12-06"


def slugify(text: str) -> str:
    s = text.lower()
    s = re.sub(r"[*'\"“”‘’]", "", s)
    s = re.sub(r"[^a-z0-9]+", "-", s)
    return s.strip("-")[:80]


def write_entry(
    *,
    entry_id: str,
    title: str,
    type_: str,
    notes: str,
    tags: list[str],
    read_status: str = "n/a",
    status: str = "shelved",
    url: str | None = None,
    authors: str | None = None,
    count: int | None = None,
    channel: str | None = None,
) -> Path:
    ENTRIES.mkdir(parents=True, exist_ok=True)
    path = ENTRIES / f"{entry_id}.md"
    safe_title = title.replace('"', '\\"')
    lines = [
        "---",
        f"id: {entry_id}",
        f'title: "{safe_title}"',
        f"type: {type_}",
        f"status: {status}",
        f"read_status: {read_status}",
        f"tags: [{', '.join(tags)}]",
        f"source: {SOURCE}",
        f"added: {ADDED}",
    ]
    if authors:
        lines.append(f"authors: {authors}")
    if url:
        lines.append(f"url: {url}")
    if channel:
        lines.append(f"channel: {channel}")
    if count is not None:
        lines.append(f"count: {count}")
    lines.append("---")
    lines.append("")
    lines.append(notes.rstrip())
    lines.append("")
    path.write_text("\n".join(lines), encoding="utf-8")
    return path


def main() -> None:
    written: list[str] = []

    books = [
        ("mark-s-smith-early-history-of-god", "The Early History of God", "Mark S. Smith", "read", ["ANE", "Hebrew-Bible", "monotheism"], "Read (chat + physical shelf). Core ANE / early Israelite religion."),
        ("friedman-who-wrote-the-bible", "Who Wrote the Bible?", "Richard Elliott Friedman", "read", ["Hebrew-Bible", "documentary-hypothesis"], "Read. Documentary hypothesis popularization."),
        ("friedman-bible-with-sources-revealed", "The Bible with Sources Revealed", "Richard Elliott Friedman", "read", ["Hebrew-Bible", "documentary-hypothesis"], "Read. Source-critical color-coded Torah."),
        ("friedman-the-exodus", "The Exodus", "Richard Elliott Friedman", "read", ["Hebrew-Bible", "Exodus", "ANE"], "Read."),
        ("friedman-hidden-book-in-the-bible", "The Hidden Book in the Bible", "Richard Elliott Friedman", "read", ["Hebrew-Bible"], "Read."),
        ("friedman-commentary-on-the-torah", "Commentary on the Torah", "Richard Elliott Friedman", "spot", ["Hebrew-Bible", "reference"], "Spot-read / cross-referenced — large reference, not cover-to-cover."),
        ("frank-moore-cross-canaanite-myth-and-hebrew-epic", "Canaanite Myth and Hebrew Epic", "Frank Moore Cross", "read", ["ANE", "Hebrew-Bible", "Ugarit"], "Read — major ANE / Hebrew Bible classic."),
        ("youngs-analytical-concordance", "Young's Analytical Concordance to the Bible", None, "spot", ["Hebrew-Bible", "reference"], "Reference — used as lookup, not cover-to-cover."),
        ("budge-egyptian-language", "Egyptian Language", "E.A. Wallis Budge", "read", ["ANE", "Egypt", "language"], "Read / worked with."),
        ("rossini-egyptian-hieroglyphs", "Egyptian Hieroglyphs", "Stéphane Rossini", "read", ["ANE", "Egypt", "language"], "Read / worked with."),
        ("faulkner-pyramid-texts", "The Pyramid Texts", "R.O. Faulkner", "spot", ["ANE", "Egypt", "afterlife"], "Spot-read / cross-referenced — dense; opened when articles pointed there."),
        ("comparative-religious-literature", "Comparative Religious Literature", None, "read", ["comparative-religion"], "Read (exact edition TBD)."),
        ("robert-wright-evolution-of-god", "The Evolution of God", "Robert Wright", "read", ["comparative-religion", "monotheism"], "Read."),
        ("nineteenth-century-religious-thought", "Nineteenth-Century Religious Thought", None, "read", ["theology", "history"], "Read (exact title TBD)."),
        ("hackin-asiatic-mythology", "Asiatic Mythology", "J. Hackin et al.", "read", ["mythology", "comparative-religion"], "Read."),
        ("a-course-in-miracles", "A Course in Miracles", None, "read", ["mysticism", "Christianity"], "Read."),
        ("eastern-philosophy-world-classics", "Eastern Philosophy (World Classics Library)", None, "read", ["philosophy", "comparative-religion"], "Read."),
        ("ridenour-christian-without-being-religious", "How to Be a Christian Without Being Religious", "Fritz Ridenour", "read", ["Christianity"], "Read."),
        ("treace-a-year-of-zen", "A Year of Zen", "Bonnie Myotai Treace", "read", ["Buddhism", "practice"], "Read."),
        ("artscroll-stone-edition-tanach", "ArtScroll Stone Edition Tanach (pocket)", None, "read", ["Hebrew-Bible", "Tanakh"], "Owned/read trail; confirm if still on physical shelf."),
        ("tolstoy-kingdom-of-god-is-within-you", "The Kingdom of God Is Within You", "Leo Tolstoy", "unread", ["Christianity", "theology"], "Not finished; do not cite as read-through."),
        ("neumann-origins-and-history-of-consciousness", "The Origins and History of Consciousness", "Erich Neumann", "read", ["myth", "consciousness", "psychology"], "Read — myth/consciousness stack adjacent to Faith / Cosmic Hospital."),
    ]

    for entry_id, title, authors, read_status, tags, notes in books:
        write_entry(
            entry_id=entry_id,
            title=title,
            type_="book",
            authors=authors,
            read_status=read_status,
            tags=tags,
            notes=notes,
        )
        written.append(entry_id)

    playlists = [
        ("playlist-ugarit", "Ugarit", 5, "https://youtube.com/playlist?list=PLZquPRzO99jw", ["ANE", "Ugarit"], "Kevin-curated. Ugaritic material."),
        ("playlist-ancient-near-east", "Ancient Near East", 78, "https://youtube.com/playlist?list=PLvv8VQGHfpQyInB5ICw1reIXsDCCrGHBC", ["ANE"], "Kevin-curated. Broad ANE."),
        ("playlist-comparative-mythology-kevin", "Comparative Mythology (Kevin)", 8, "https://youtube.com/playlist?list=PLvv8VQGHfpQyfBLPeC03gErHkMk006Qjj", ["mythology", "comparative-religion"], "Kevin-curated comparative mythology."),
        ("playlist-crazy", "crazy", 35, "https://youtube.com/playlist?list=PLvv8VQGHfpQxoDLa0uXloueb6tUtedvPw", ["ANE", "Hebrew-Bible", "Enoch", "Faith"], "Kevin-curated Faith / Bible / ANE: flood stories, Enoch, Canaanite gods (Baal, Anat, Mot, Resheph, etc.). One PIE creation video. Last item is a UFO iceberg — fringe, not scholarship."),
        ("playlist-center-place", "Center Place", 30, "https://youtube.com/playlist?list=PLGkqRDKhIGKI", ["theology", "Hebrew-Bible", "Christianity", "mysticism", "Gnosticism"], "Kevin-curated Centre Place lectures (John Hamer, Toronto) — popularizing academic biblical history / theology / mysticism, not primary scholarship. Afterlife, Enoch, Christian mysticism series, Gnostic gospels, Trinity/Arianism, Josiah & monotheism, canonization, Paul/Johannine community, etc."),
        ("playlist-world-mythology-crashcourse", "World Mythology", 42, "https://youtube.com/playlist?list=PL8dPuuaLjXtNCG9Vq7vdvJytS-F-xGi7_", ["mythology"], "CrashCourse."),
        ("playlist-comparative-mythology-ken", "Comparative Mythology (Ken)", 19, "https://youtube.com/playlist?list=PLQ4mUjohT7eXqRmam1_RhePalb5DaKLct", ["mythology", "comparative-religion"], "Ken channel."),
        ("playlist-the-bronze-age-history-time", "The Bronze Age", 10, "https://youtube.com/playlist?list=PL4kqG-CL4ToARSQlWqu6jRzeEnbFAQCkB", ["ANE", "Bronze-Age"], "History Time."),
        ("playlist-history-and-civilization", "History and Civilization", 15, "https://youtube.com/playlist?list=PL4pSZ5yOhlIkQDXi5BEjrwsrHnsDvI-MA", ["ANE", "history"], "Study of Antiquity and the Middle Ages."),
        ("playlist-ancient-near-eastern-myth-ziff", "Ancient Near Eastern Myth", 26, "https://youtube.com/playlist?list=PLfHWFPpm5iwTsb2vAVR2rRSpZG20OOlop", ["ANE", "mythology"], "Ziff Edu."),
        ("playlist-old-testament-bibleproject", "Old Testament", 41, "https://youtube.com/playlist?list=PLH0Szn1yYNeeVFodkI9J_WEATHQCwRZ0u", ["Hebrew-Bible"], "BibleProject."),
        ("playlist-torah-series-bibleproject", "The Torah Series", 7, "https://youtube.com/playlist?list=PLH0Szn1yYNee8aedW_5aCpnzkxnV7VQ3K", ["Hebrew-Bible", "Torah"], "BibleProject."),
        ("playlist-bronze-age-jebryak", "Bronze Age (3000 BC–776 BC)", 173, "https://youtube.com/playlist?list=PLrqMCFSpFn4uxgxAq_sp7Zl7iYumSj_JV", ["ANE", "Bronze-Age"], "JEBryak."),
    ]

    for entry_id, title, count, url, tags, notes in playlists:
        write_entry(
            entry_id=entry_id,
            title=title,
            type_="playlist",
            url=url,
            count=count,
            tags=tags,
            notes=notes,
        )
        written.append(entry_id)

    write_entry(
        entry_id="video-middle-bronze-age-dig",
        title="The Middle Bronze Age: A Survey of the Ancient Near East",
        type_="youtube",
        url="https://www.youtube.com/watch?v=kovkNdvNxH4",
        channel="Dig.",
        tags=["ANE", "Bronze-Age"],
        notes="Added 2026-11-05 (FMS-47). Gateway survey; sits with ANE religion wiki pages.",
    )
    written.append("video-middle-bronze-age-dig")

    wiki_ane = [
        ("wiki-yam-god", "Yam (god)", "https://en.wikipedia.org/wiki/Yam_(god)", ["ANE", "Ugarit", "Chaoskampf"]),
        ("wiki-tiamat", "Tiamat", "https://en.wikipedia.org/wiki/Tiamat", ["ANE", "Mesopotamia", "Chaoskampf"]),
        ("wiki-chaoskampf", "Chaoskampf", "https://en.wikipedia.org/wiki/Chaoskampf", ["ANE", "mythology"]),
        ("wiki-high-place", "High place", "https://en.wikipedia.org/wiki/High_place", ["ANE", "Hebrew-Bible"]),
        ("wiki-shapshu", "Shapshu", "https://en.wikipedia.org/wiki/Shapshu", ["ANE", "Ugarit"]),
        ("wiki-henosis", "Henosis", "https://en.wikipedia.org/wiki/Henosis", ["mysticism", "Neoplatonism"]),
    ]
    for entry_id, title, url, tags in wiki_ane:
        note = "Gateway Wikipedia page (FMS-47 / later adds). Starting point, not scholarship by itself."
        if entry_id == "wiki-henosis":
            note = "Gateway for Faith / Cosmic Hospital adjacency — mystical union language (Plotinus; Iamblichus via theurgy). Not proof of Cosmic Hospital."
        write_entry(
            entry_id=entry_id,
            title=title,
            type_="article",
            url=url,
            tags=tags,
            notes=note,
        )
        written.append(entry_id)

    copper_exodus = [
        ("https://thebiblefornormalpeople.com/first-of-all-there-is-no-conspiracy-a-review-of-patterns-of-evidence-exodus-1/", "Patterns of Evidence Exodus review (Bible for Normal People)", ["Exodus", "Hebrew-Bible"]),
        ("https://en.wikipedia.org/wiki/Historicity_of_the_Bible", "Historicity of the Bible", ["Hebrew-Bible", "history"]),
        ("https://en.wikipedia.org/wiki/Ancient_Semitic_religion", "Ancient Semitic religion", ["ANE"]),
        ("https://en.wikipedia.org/wiki/Kassite_deities", "Kassite deities", ["ANE", "Mesopotamia"]),
        ("https://en.wikipedia.org/wiki/Babylonia", "Babylonia", ["ANE", "Mesopotamia"]),
        ("https://en.wikipedia.org/wiki/Chaldea", "Chaldea", ["ANE", "Mesopotamia"]),
        ("https://en.wikipedia.org/wiki/Jordan#Ancient_period", "Jordan — Ancient period", ["ANE", "geography"]),
        ("https://en.wikipedia.org/wiki/Ophir", "Ophir", ["Hebrew-Bible"]),
        ("https://en.wikipedia.org/wiki/Kish_(Sumer)#First_Dynasty_of_Kish", "Kish — First Dynasty", ["ANE", "Sumer"]),
        ("https://en.wikipedia.org/wiki/Sumerian_King_List", "Sumerian King List", ["ANE", "Sumer"]),
        ("https://en.wikipedia.org/wiki/Apkallu#Uanna_(Oannes)_or_Adapa_?", "Apkallu — Uanna / Adapa", ["ANE", "Mesopotamia"]),
        ("https://en.wikipedia.org/wiki/Apkallu#Uruk_List_of_Kings_and_Sages", "Apkallu — Uruk List of Kings and Sages", ["ANE", "Mesopotamia"]),
        ("https://en.wikipedia.org/wiki/Jushur", "Jushur", ["ANE", "Sumer"]),
        ("http://www.oldest.org/religion/books-in-the-bible", "Oldest.org — Books in the Bible", ["Hebrew-Bible", "gateway"]),
    ]
    for url, title, tags in copper_exodus:
        entry_id = "bookmark-" + slugify(title)
        write_entry(
            entry_id=entry_id,
            title=title,
            type_="article",
            url=url,
            tags=tags + ["Copper-Bough"],
            notes="From The Copper Bough dump (Exodus / Bible / ANE religion). Weight as gateway unless primary.",
        )
        written.append(entry_id)

    copper_myth = [
        ("https://en.wikipedia.org/wiki/Proto-Indo-European_mythology", "Proto-Indo-European mythology", ["mythology", "PIE"]),
        ("https://en.wikipedia.org/wiki/Paleolithic_religion", "Paleolithic religion", ["religion", "deep-time"]),
        ("https://en.wikipedia.org/wiki/Evolutionary_origin_of_religions", "Evolutionary origin of religions", ["religion", "comparative-religion"]),
        ("https://en.wikipedia.org/wiki/Proto-religion", "Proto-religion", ["religion", "deep-time"]),
        ("https://en.wikipedia.org/wiki/Urreligion", "Urreligion", ["religion", "deep-time"]),
        ("https://en.wikipedia.org/wiki/Bear_worship", "Bear worship", ["religion", "deep-time"]),
        ("https://en.wikipedia.org/wiki/List_of_deities_by_classification", "List of deities by classification", ["mythology", "reference"]),
        ("https://en.wikipedia.org/wiki/Lists_of_deities", "Lists of deities", ["mythology", "reference"]),
        ("http://www.oldest.org/structures/temples", "Oldest.org — Temples", ["religion", "gateway"]),
    ]
    for url, title, tags in copper_myth:
        entry_id = "bookmark-" + slugify(title)
        write_entry(
            entry_id=entry_id,
            title=title,
            type_="article",
            url=url,
            tags=tags + ["Copper-Bough"],
            notes="From The Copper Bough dump (myth / religion comparative, deep time).",
        )
        written.append(entry_id)

    ane_scripts = [
        ("https://en.wikipedia.org/wiki/Cuneiform", "Cuneiform", ["ANE", "writing"]),
        ("https://en.wikipedia.org/wiki/Proto-Sinaitic_script", "Proto-Sinaitic script", ["ANE", "writing", "Hebrew-Bible"]),
        ("http://www.omniglot.com/writing/phoenician.htm", "Omniglot — Phoenician", ["ANE", "writing"]),
        ("http://www.omniglot.com/writing/protosinaitc.htm", "Omniglot — Proto-Sinaitic", ["ANE", "writing"]),
        ("https://en.wikipedia.org/wiki/History_of_writing", "History of writing", ["writing", "ANE"]),
    ]
    for url, title, tags in ane_scripts:
        entry_id = "bookmark-" + slugify(title)
        write_entry(
            entry_id=entry_id,
            title=title,
            type_="article",
            url=url,
            tags=tags + ["Copper-Bough"],
            notes="From The Copper Bough dump (writing systems) — ANE / Hebrew Bible adjacent.",
        )
        written.append(entry_id)

    write_entry(
        entry_id="doc-theology-challenge-lock",
        title="Responses to Challenges (locked)",
        type_="other",
        url="https://docs.google.com/document/d/1F60HaOwXuERbR-KyrFGgOtqgytf1mpCYbZmY0FRhHx4/edit",
        tags=["theology", "guardrails", "midrash"],
        notes="Theology challenge lock (beliefs / midrash / guardrails). Pointer from shelf.md; paste into repo later if desired.",
    )
    written.append("doc-theology-challenge-lock")

    raindrop_myth = [
        ("https://odysseythepodcast.com", "ODYSSEY: THE PODCAST", ["mythology", "classics"]),
        ("https://trojanwarpodcast.com", "TROJAN WAR: THE PODCAST", ["mythology", "classics"]),
        ("https://chs.harvard.edu/CHS/article/display/1302", "Gregory Nagy, The Epic Hero", ["mythology", "classics"]),
        ("http://www.artscroll.com/Products/9781422610039.html", "ArtScroll Stone Edition Tanach (product page)", ["Hebrew-Bible", "Tanakh"]),
    ]
    for url, title, tags in raindrop_myth:
        entry_id = "bookmark-" + slugify(title)
        write_entry(
            entry_id=entry_id,
            title=title,
            type_="article",
            url=url,
            tags=tags + ["Raindrop-Hobbies"],
            notes="From Raindrop Hobbies collection — myth / classics / Tanach adjacent.",
        )
        written.append(entry_id)

    # fringe low-weight kept as labeled entries
    fringe = [
        ("http://pyramid-mysteries.com/?page=translation&top=dendera_e", "Pyramid Mysteries — Dendera", ["fringe", "Egypt"]),
        ("https://www.bibliotecapleyades.net/universo/siriusmystery/siriusmystery_appendix02.htm", "Biblioteca Pleyades — Sirius Mystery appendix", ["fringe"]),
    ]
    for url, title, tags in fringe:
        entry_id = "bookmark-" + slugify(title)
        write_entry(
            entry_id=entry_id,
            title=title,
            type_="article",
            url=url,
            tags=tags + ["Copper-Bough", "low-weight"],
            notes="Fringe / low-weight. Do not treat as scholarship.",
            status="shelved",
        )
        written.append(entry_id)

    print(f"Wrote {len(written)} entries to {ENTRIES}")


if __name__ == "__main__":
    main()
