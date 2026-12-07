---
name: bookshelf-import
description: Imports a research source (YouTube, book, PDF, AI chat, white paper, article) into theology bookshelf/entries with metadata. Blobs go in gitignored raw-exports/bookshelf. Use when Kevin pastes a URL or drops a file for context.
---

# Bookshelf import

1. Determine `type`: youtube | playlist | book | pdf | ai_chat | white_paper | article | other.
2. Create `bookshelf/entries/<id>.md` with frontmatter: id, title, type, status, read_status, tags, url/authors, added, notes.
3. If a file: store under `raw-exports/bookshelf/<id>/` (gitignored); set `blob` in frontmatter.
4. AI chats: tag client vs model sides; model text is never voice evidence.
5. Regenerate or append `bookshelf/index.md`.
6. If the source nails a series claim, add its id under that claim’s `sources` in `canon/claims.md`.
