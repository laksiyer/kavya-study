# Project checkpoint — 2026-12-11

## Version 0.1: private local prototype
- Source: कुमारसम्भवम्.docx, original personal study manuscript (162 rendered pages).
- Parsed Word XML: 4,404 paragraphs, 183 distinct media files, 186 image placements. The separate private archive contains all 183 byte-exact original media, paragraph JSON, source XML, marker list and image catalogue. Keep original DOCX as canonical source for layout, highlights, formatting and other Word details.
- 622 numbered marker occurrences across 8 sargas; duplicates and missing 2.35 label require audit. Counts of raw markers by sarga: 60, 68, 77, 48, 87, 96, 95, 91. These are not verified unique verse counts. Later image associations are candidate previous/next marker anchors only; no claim of verse-level validation.
- Pilot covers 1.1–1.16, 24 distinct original verse images plus the cover, displayed as local optimized WebP derivatives. No image generated or replaced. Full-resolution originals live in separate archive.
- Pilot uses exact source paragraph text for original notes and preserves links. Mūla line breaks and display punctuation are presentation normalization; text has not been checked against an edition. Initial UI titles and visual descriptions are new editorial labels. One preliminary English rendering and literary note on 1.1 are explicitly marked draft.
- All image rights unverified. Local only. No GitHub publishing. No external runtime dependencies, no data sent by this page; opening external reference links is optional.
- Sanskrit Documents source for future verse collation: https://sanskritdocuments.org/doc_z_misc_major_works/kumArasambhavam.html
- M. R. Kale edition catalogue for future Mallinātha transcription: https://onlinebooks.library.upenn.edu/webbin/book/lookupid?key=olbp93921

## Next batch
1. User reviews the design and confirms image grouping in 1.1–1.16.
2. Obtain/inspect an edition of Mallinātha's सञ्जीविनी; transcribe and cite 1.1–1.5, collate mūla and distinguish manuscript notes from new material. Do not invent missing text.
3. Extend to 1.16, then first sarga. Add grammar, chandas and literary analysis selectively.
4. Audit image rights and historical/natural-history accuracy gradually. Prepare a separate publishable build only after rights clearance.

## 0.2 design and scholarship pilot
- Sanskrit-first reader with original CSS/SVG lotus ornaments; original 16 verse data and image files unchanged.
- All English scholarly content is in closed details elements. Separate Kale notes and translation, Mallinātha translation, rasa, dhvani and alaṅkāra sections. Existing original notes are unchanged, including any embedded English phrases.
- KS 1.1: 1888 Wikisource scan-leaf 2/3 transcription consulted; short authentic excerpts, linked witness, preliminary English rendering and separately labeled interpretation. Full Sanskrit transcription and exact translation still require checking the scan. Kale edition catalogued but actual notes not imported.
- Dhvanyāloka II: KS 6.84 and variant केवलम् vs पार्वती; IV: KS 1.49 and 3.53, renewed description. Links in reader; later verse pages not built yet.
- Next: verify printed scan and complete KS 1.1–5, obtain Kale pages, add source record for each assertion. No public publishing.

## 0.3 — first five scholarly layers and digital commentary importer
- Added draft editorial verse translations, padaccheda, grammar, rasa/dhvani and commentary-based alaṅkāra for 1.1–5; Mallinātha English principal-sense renderings for 1.2–5 (not full line-by-line translations). Source-linked, no assertion of scan collation.
- Editable witnesses located: Sanskrit Wikisource plain commentary chapter and 1955 Nirnaya Sagar chapter. Direct network fetch from sandbox failed; local Python importer with Windows BAT retrieves the former, saves raw chapter and revision and maps 1–16 using numbered commentary endings. Import not yet performed on live data. 1.1 prior excerpt preserved; other original Sanskrit commentary fields await import. No fabricated source text.
- Added scholarship to search, imported Sanskrit commentary opens in single-verse mode, English always closed initially. Original notes/images unchanged. Next: run importer, inspect real output and collate; finish exact full English translation; obtain Kale's actual public-domain notes.

## Permanent package (v0.3 content)
- Consolidated folder layout for F:\github\kavya-study. Full distribution includes the original-image archive ZIP under private/archive; lightweight distribution omits that archive. No new scholarship or image edits. Original DOCX is retained by user separately.
- All private/ files ignored by Git. Local backup required; future public export not built.
- Live Mallinatha import remains unverified; protect existing imports and edits on updates.

## v0.4 public publishing workflow
- Separate generated docs/ for main /docs GitHub Pages. Private reader and all original data unchanged. Initial build: 16 verses; draft scholarship 1–5; no cleared images or approved personal notes yet; full imported commentary excluded by default. No new scholarly transcription or corrections.
- Public release config: private/public-release.json (optional, not bundled); approve images with metadata, enter reviewed notes, optionally enable imported Mallinatha after attribution review. Read PUBLICATION.md.
- First setup requires GitHub Desktop repository creation and Pages settings. No remote publishing performed here.


## v0.5 — Author’s study notes (2026-12-11)
The user approves publication of their original study notes as a separate section, स्वाध्यायटिप्पण्यः (Author’s Study Notes). Keep them verbatim, clearly distinguished from Mallinātha, Kale, and new editorial analysis. The first 16 verses’ original notes are published by default, uncollated, in a closed dropdown. Set `publish_pilot_author_notes` to `false` in `private/public-release.json` to disable automatic pilot notes; explicit `approved_notes` overrides remain supported. Review future verse notes before export, especially English or third-party excerpts. Original images are preferred. No watermark is not evidence of permission; the existing rights/attribution gate remains unchanged. Preserve original images privately and use licensed equivalents or independently composed illustrations when needed.
