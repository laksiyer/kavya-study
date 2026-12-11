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

## 2026-12-11: v0.6 हिमालयवर्णनम् (1.1–1.16)
- Added draft padaccheda, separate editorial anvaya, independent English verse translation, selected verbal and nominal forms for all 16. Added source-linked brief commentary findings and literary observations for 1.6–1.16; previous 1.1–1.5 commentary drafts retained. Not full English commentary or a completed critical edition.
- Nine distinct licensed Wikimedia Commons alternatives catalogued; two (cow/calf/milker and elephant against tree) visually inspected directly, others source/description selected and require visual comparison. Originals unchanged. No unlicensed images added. Internet download blocked in development environment; use `import-himalaya-images.bat` locally, then build. Actual downloads not tested live.
- Sanskrit commentary import must run locally via `import-mallinatha.bat`. Public default config now permits source-attributed Wikisource import; existing explicit private release config still controls its own settings.
- Kale 1917 edition located, not yet transcribed into website. No claim of complete Kale notes or translation. Review full commentary and scan before finalizing. Note 1.17 concludes the mountain's royal status before 1.18 begins marriage narrative; current pilot remains 1.1–1.16.
- Public build validated locally: 16 verses, original notes separate, all seven study-layer keys present for all 16. No original assets copied into public output. GitHub deployment not performed here.

## 0.7 — first-release candidate (1.1–1.17)
- Added verse 1.17 from original manuscript paragraphs 126–130, including verbatim notes; extension data separate so existing private files are not overwritten.
- Expanded English commentary renderings for 1.2–1.17 using Mallinātha's digital Sanskrit witness (1.1 retains prior extended draft); these are editorial renderings, not printed-edition-collated complete translations of every quoted authority. All 17 have independent English verse drafts and selected grammar. Metre and exhaustive word coverage are not complete.
- Located digital OCR of Kale 1917: https://vishvasa.github.io/purANam/shaivam/kAvyam/padyam/kAlidAsaH_kumAra-sambhavam/TIkAH/kAle/ ; linked Canto I translation and notes separately. New import-kale.py saves raw witness and imports both layers atomically only after consecutive boundaries 1–18 are detected. OCR damage remains; no claim of corrected transcription. Live source fetch unavailable in sandbox; synthetic tests only. Original Sanskrit commentary import extended to 17. Nine previously identified image alternatives remain candidates pending successful download/visual review. No new original image substituted or rights bypassed.
- Run prepare-release.bat online, inspect imported commentary, notes and images, preview docs/index.html, and commit/push only after review. Build exports 17 verses, 17 original note sets, draft scholarship; without live imports, zero full imported commentaries or images. Keep existing private data and archive. No deployment performed here.
