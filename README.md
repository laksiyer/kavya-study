# काव्याध्ययनम् — public workflow v0.4

**Current instructions:** See [PUBLICATION.md](PUBLICATION.md). `open-study.bat` opens the private edition; `build-site.bat` creates the public `docs/` edition; `publish.bat` supports normal pushes after GitHub setup. Previous instructions below are historical; the public build now exists. Never publish private/ or use the repository root as the Pages source.

---

# काव्याध्ययनम् — permanent local project

Permanent location: F:\github\kavya-study

## First setup (Windows)
1. Back up your current kavya-study folder before replacing anything.
2. Extract the contents of this ZIP directly into the existing kavya-study folder. Do not create another nested kavya-study folder. The private folder is already included.
3. If Windows asks about replacing files, replace the old version only if you have not edited it or run the commentary importer. If you have, preserve your edited files and private/mallinatha-import.js and private/sources before merging.
4. Double-click open-study.bat to read the site. No server is needed.
5. Optional: run import-mallinatha.bat while online (Python 3 required), then reopen the reader. The live download has not yet been tested by us.
6. Keep your original कुमारसम्भवम्.docx in private/archive/ (or another private backed-up location). The full package includes the original-image and extracted-text archive ZIP in private/archive/. Leave it zipped until needed. The lightweight package does not include it.

## GitHub
The current reader is PRIVATE / LOCAL ONLY. Do not enable GitHub Pages or publish it as-is. `.gitignore` excludes private/ including the images, class notes, original manuscript, imported text and archive. A GitHub backup will therefore NOT back up these files. Maintain a separate local or private backup of the entire project. If GitHub Desktop already shows files in private/ as tracked, stop and inspect before committing or pushing; .gitignore does not untrack existing files. Never force-add private/.

A separate public build with rights-cleared content will be designed later. The intended public repository name is kavya-study. The private reader currently needs private/; copying just tracked files to another machine will not work.

## Future updates
Keep this root folder permanently. Back it up before applying any new ZIP. Future updates should be targeted patches preserving private source data, imported files, notes and images. Keep AGENTS.md and PROJECT_STATUS.md at the root. No new scholarly content is added in this packaging update; it contains the v0.3 reader.

---

# सचित्रं कुमारसम्भवम् — local study prototype

Unzip to a folder such as F:\github\kavya-study-private. Double-click open-study.bat (Windows) or index.html. No install, server or Internet required. On mobile, the श्लोकाः button opens verse navigation; use the browser locally if supported. The private folder contains manuscript-derived text and image previews, so do not publish or upload it to a public repository. Keep the separate private archive locally; do not unzip its contents into a public web root.

Use the left navigation, previous/next, continuous reading, text-size toggle, reading-only view, searchable verses and notes, and click images to enlarge. Original notes are not edited. Additional layers are placeholders except a clearly marked draft on 1.1. Full original files are in the separate archive; the local previews are compressed derivatives of the same selected images, not recreated pictures.

See AGENTS.md and PROJECT_STATUS.md for editorial policy and handoff.

Version 0.2: Sanskrit-first literary layers, collapsed English, lotus motif, linked source examples, preliminary KS 1.1 commentary rendering. Not a completed edition.

## Version 0.3: Importing the Sanskrit commentary
The first five verses now have additional study layers, including editorial translations, provisional renderings of Mallinātha, grammar and poetics. To populate the full Sanskrit commentary for verses 1–16, double-click `import-mallinatha.bat` once while online (requires Python 3), then reopen `open-study.bat`. The importer retrieves the editable first-sarga text from Sanskrit Wikisource, saves its revision and original extracted chapter text, and maps the first sixteen commentary blocks by their printed verse numbers. It refuses to replace data if any pilot verse is missing or duplicate. The importer has been tested with a synthetic representative fixture but not against a live API response in this environment, where outbound requests fail. If downloading fails, save the chapter's copied plain text as UTF-8 and run `py -3 import-mallinatha.py path-to-text.txt`. The imported text is explicitly an uncollated witness; no automatic spelling corrections. Source: https://sa.wikisource.org/wiki/कुमारसम्भवम्_-_मल्लिनाथः/प्रथमः_सर्गः ; Wikisource transcription attribution and CC BY-SA license recorded. Kale's translation/notes are still pending. All English study layers are collapsed by default.


## v0.5 — Author’s study notes (2026-12-11)
The user approves publication of their original study notes as a separate section, स्वाध्यायटिप्पण्यः (Author’s Study Notes). Keep them verbatim, clearly distinguished from Mallinātha, Kale, and new editorial analysis. The first 16 verses’ original notes are published by default, uncollated, in a closed dropdown. Set `publish_pilot_author_notes` to `false` in `private/public-release.json` to disable automatic pilot notes; explicit `approved_notes` overrides remain supported. Review future verse notes before export, especially English or third-party excerpts. Original images are preferred. No watermark is not evidence of permission; the existing rights/attribution gate remains unchanged. Preserve original images privately and use licensed equivalents or independently composed illustrations when needed.

### v0.6 update (1.1–1.16)
Extract incremental ZIP directly into the permanent project root, preserving `private/` and `.git/`.
1. Run `import-mallinatha.bat` (online, Python 3); check the output for successful mapping of verses.
2. Run `import-himalaya-images.bat` (online, Python 3). Nine identified source photographs will be attempted; unavailable or mismatched licenses are skipped. Cached images are distinct from original images.
3. Run `build-site.bat` and preview; use GitHub Desktop commit/push after reviewing. If `private/public-release.json` exists and explicitly disables imported commentary, set `publish_imported_mallinatha` to true there only when you intend to publish the attributed source text.
4. Original image archive and personal data are not altered. Kale and complete English Mallinātha translation are still pending; see PROJECT_STATUS.md.

## Current instructions: v0.7 first-release candidate (supersedes older setup above)
Extract this incremental update directly into F:\github\kavya-study, after making a backup. Do not replace or delete private/ or .git/. Run prepare-release.bat online (Python 3 via py launcher). It attempts Mallinātha, Kale and image imports and then generates docs/. It reports failures rather than claiming successful imports. If an import fails, the existing data are retained where possible; inspect console messages and private/sources/. Reopen open-study.bat for the local version. Review the public edition in docs/index.html, then run check-public.bat and use GitHub Desktop to commit/push. Pages must use main /docs.
Kale import fallback: save both linked Canto I pages as UTF-8 plain text or HTML, then run `py -3 import-kale.py translation.txt notes.txt`. Both must parse before replacing private/kale-import.js. Uncorrected OCR can be difficult to read, especially Sanskrit quotations; compare with the scan. See PROJECT_STATUS.md for current limitations.
