# मेघदूतम् | काव्याध्ययनम्

## Setup (one time)
1. Back up your existing F:\github\kavya-study folder. Extract the ZIP into that same project folder, not into a nested folder. This is the first Meghadutam module; do not re-extract its private notes over later edits.
2. Run setup-meghadutam.bat. It adds the module to the existing v0.7 public builder and its Git path guard, backing up the old scripts under private/meghadutam/integration-backup. It generates and previews the public edition. Nothing is pushed.
3. Inspect the page and all study notes, external quotations and commentary transcription before committing. The initial six files are on the public export allowlist as requested for the teaching page; remove any filename from private/meghadutam/approved-files.json if not ready. This is not a rights or textual verification of every passage. Do not commit private/.
4. Use GitHub Desktop to review and commit the added module code, root integration scripts and docs/ output. Run check-public.bat. After push, the page will be at https://laksiyer.github.io/kavya-study/meghadutam/ and linked from the Kumarasambhava page. The existing root page remains the Kumarasambhava reader.

## Your ongoing Obsidian workflow
- Original source files: private/meghadutam/original/ (unaltered, do not edit or publish).
- Editable normalized files: private/meghadutam/notes/ (one Markdown file per verse, e.g. MD_1.7.md or MD_2.1.md).
- Template: private/meghadutam/TEMPLATE.md. Copy it into notes/ as MD_1.7.md, edit the title and paste four pādas under मूलम्. You can leave the other scholarly headings empty, and just write class notes under स्वाध्यायटिप्पण्यः; subheadings use ###. If you copy the commentary, use its own section. Keep English in its own heading beginning English: (closed by default). All main sections use ##; don't repeat an identical main heading.
- Open the notes folder as an Obsidian vault or copy the template to your existing vault and sync the edited file manually. Existing wiki links display as named references only; target notes were not supplied. Links to actual external URLs remain clickable.
- Run open-meghadutam.bat for a private preview of all files. No network or image download needed.
- To approve a new verse for public export, add its filename to private/meghadutam/approved-files.json after review. Run build-site.bat to regenerate both works. No manual editing in docs/. Public export includes all nonempty sections of approved Markdown files: keep confidential material in separate unapproved files, not inside an approved file. If you edit an approved file, review it again before building/pushing.

## Editorial rules
- Do not invent Mallinatha, Kale or traditional classifications. The supplied commentary transcription remains provisional; comparator sources are linked, not claimed as its original edition. A few suspected additions have been removed from the commentary panel and retained separately, with review notes. The original files remain authoritative records of the notes.
- Compound analysis, vocabulary, sentence construction, simple Sanskrit, interpretation and external examples are retained as supplied study material. No assumption that every line is the user's own authorship. All original notes are preserved byte-for-byte in the archive, even empty headings, duplicate notes and unresolved links. New editorial translations and root selections are labelled drafts.
- No pictures for Meghadutam; no changes to Kumarasambhava pictures or existing scholarship. Full commentary English translation, Kale's notes, complete grammar and dhvani study remain future work.

## v0.2 recovered references
The PDF reference catalogue is optional and is read at build time. The original Markdown ![[target#heading]] embeds stay editable. If an exact target is in private/meghadutam/references-from-pdf.json, its recovered text displays in an expandable panel with its PDF filename and page. Otherwise it displays by name only. To extend the catalogue use the same JSON fields source, page, text; do not publish confidential or unlicensed material. Review all recovered quotations before publishing.

## 0.3 library update
Requires installed 0.1 and 0.2. Back up your project. Extract into its root, rerun setup-meghadutam.bat once, then use build-site.bat as usual. Public library is docs/index.html; Kumārasambhava is docs/kumarasambhava.html; Meghadūtam remains docs/meghadutam/index.html. Review both links, run check-public.bat, then commit/push in GitHub Desktop. No existing notes or private images are overwritten. See PROJECT_STATUS.md for Kale source and editorial priority.

## 0.4 Kale references
Requires the library update 0.3 and earlier installed notes. Back up, extract into the existing project, and run build-site.bat (or open-meghadutam.bat for private preview). The build reads private/meghadutam/kale-references.json and places two closed English panels for each covered verse. Original source links and printed page references refer to the 1934 third revised edition; summaries are editorial reading guides, not verbatim Kale. Full transcription awaits an accessible, rights-cleared early edition (1900 or 1926), or permission. No network downloads are needed for building; links require internet to open. No note files or Kumārasambhava files are overwritten.

## v0.5: User-supplied Kale source, private reader

The supplied 1934 revised third edition is a 252-page image-only scan. `private/meghadutam/sources/kale-1934/` stores the original PDF unchanged and 13 rendered note pages. `kale-local-source.json` stores manually transcribed translations for Pūrvamegha 1–6 and printed-page ranges for the complete notes. Transcription preserves wording with normalized typography; not a critical collation. Notes are facsimiles, not editable text. Shared page boundaries can show neighboring verses. Open `open-meghadutam.bat` to rebuild and read the private edition. No new dependencies, no network downloads. The public build retains the v0.4 source links and summaries, not the supplied PDF, its page renders, or the full transcribed translations. Keep the private folder untracked. The PDF contains both translations and notes sections; Sanskrit printed pagination appears to skip pp. 64–65 (Uttaramegha 19–20); verify before relying on it for a complete Sanskrit edition.

## v0.6: First six verses — expanded scholarly study

Requires v0.5 installed (earlier 0.1–0.4 modules and library should already be installed). Extract this incremental update into the project root. No original note files, source scan, or prior image assets are included or overwritten. Run `open-meghadutam.bat` for private study and `build-site.bat` for public output. No downloads required.

- `private/meghadutam/kale-transcription/1.1.md` through `1.6.md`: editable transcription drafts of Kale's 1934 English notes, printed pp. 1–13, organized by verse with page references and footnotes. The separate `introduction.md` contains his notes preceding verse 1. Brackets flag residual incomplete or uncertain readings. The complete page facsimiles remain the authoritative comparison; do not silently resolve uncertain quotations. The private reader displays the editable text and the original page images separately. This is not a diplomatic or fully collated transcription.
- `private/meghadutam/scholarship/1.1.md` through `1.6.md`: substantial English translations of the supplied Sanskrit Sanjīvanī, including lexicon, grammatical and textual arguments, and separate Sanskrit literary observations. Draft translations, not Kale's translation. Printed Sanskrit page references provided. Public and private reader include these original editorial layers. No alteration to the underlying supplied Mallinātha text.
- `private/meghadutam/scholarship/grammar.tsv`: 119 contextual entries, including 109 surface padas and 10 selected compound-internal verbal derivatives. UTF-8 TSV, editable in a text editor or spreadsheet application. Nominal forms and verbal derivatives are differentiated pedagogically; declined derivatives can also be subantas. The tables are filtered by category and preserve word order. No exhaustive derivation of each compound member or fully collated Pāṇinian analysis is claimed.
- Public output continues to exclude all local Kale scans, verbatim English translations and editable notes drafts. It keeps the earlier source links and summaries; don't export the private text without checking republication rights. English panels remain closed by default.

Use the original Markdown note files for future classroom annotations. Keep the separate scholarship sidecars for editorial translations and grammatical data; no need to copy the source commentary or Kale notes into every personal note.

## v0.7 installation
Extract the overlay at the existing kavya-study root (requires v0.6 and the integrated library). Run `setup-meghadutam-v07.bat`, then `check-public.bat`. The installer merges the four new private editable notes and grammar entries without overwriting any differing local note; back up your repository first. The shared audio control is collapsed by default. Select local files; no audio is published. See `shared-audio/README.md`. The new text uses Kale's order (9 तां चावश्यम्, 10 मन्दं मन्दम्). Existing images and other works are untouched.
