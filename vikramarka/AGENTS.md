# विक्रमार्कचरित्रम् — agent handoff

Permanent repo: F:/github/kavya-study. Read root AGENTS.md and vikramarka/PROJECT_STATUS.md first. This is one module of the shared library alongside Kumārasambhava, Meghadūtam and Kaliviḍambanam. Never overwrite their data, private sources, notes, or rights approvals.

## Source and scholarly rules
- Source of record: private/vikramarka/Vikramarka_Charitram.md, user digitization of 1905 text, with 1944 reconstructions. Preserve byte-for-byte unless the user explicitly approves a documented correction. Keep all 34 sections, 124 stable verse IDs, 121 apparatus entries and printed readings. Do not silently normalize the source.
- private/vikramarka/reading-aids.json holds teaching drafts keyed by section and exact original prose block or verse ID. Preserve compounds in sandhi split; show vigraha separately, contextual case/meaning and nested compounds. Do not label excerpts as complete. Sanskrit labels and Devanagari metre names. Verify against the source, and distinguish OCR uncertainties from grammar. English translation independent and hidden by default; no generated text attributed to traditional authorities.
- Sanskrit original visible by default. English, sandhi, samasa and future grammar help optional and off initially. Preserve the muted collapsed कृतज्ञता for शारदामहोदया and विवेकमहोदयः.

## Art rules
- One representative original illustration per chapter (32 stories + prologue + epilogue). Vintage Indian narrative-comic ink/watercolor, no copied panels, no embedded lettering. Select the scene using the exact source, not another recension. Choose source-faithful narrative scenes; do not exclude user-approved story illustrations merely because they depict the original narrative violence. Stories 7 and 12 are explicitly retained at the user’s request. Keep Vikrama, Bhoja and other kings distinct. Record exact source quote, title and artistic caveats in art/manifest.json.
- Throne: exactly 32 ordinary steps with 32 small carved wooden śālabhañjikā reliefs, one beneath each tread. Not human-sized women on the sides. The count-verified throne.svg is the master. Jewel-inlaid divine throne; empty when Bhoja approaches. The wood/geometry is artistic reconstruction.
- Viṣṇu: Ādiśeṣa's expanded hoods directly over his head; four anatomically coherent arms, two per side, appropriate śaṅkha, cakra, gadā and padma. Chapter 8 approved correction is story-08.webp. Do not replace it with earlier flawed versions.
- Before publishing any generated art, inspect anatomy, count-sensitive structures, source characters and scene. No unsupported claims that generated paintings are exact historical reconstructions.

## Build and release
- vikramarka/build.py renders the original and approved editorial aids; reader.html holds shared styling and navigation. art/manifest.json controls published artwork; translations.json holds independent full translations.
- setup-vikramarka.bat calls install.py (safe seed merge and whitelist), then build-site.py. Local reader open-vikramarka.bat. Public output docs/vikramarka/index.html. GitHub Pages main /docs. Run check-public.bat; review Git changes manually before commit/push. Never force-add private/ or publish private PDF/notes. Never force-push.
- Every update cumulative where practical; preserve local source and aid changes. Test standalone and integrated builds, exact verse IDs, captions, hidden help, and all image paths. Update PROJECT_STATUS.md and report what was actually tested. Do not use promotional image text as evidence of release coverage.

## Resume
Current v0.5: all Sanskrit text; art 13/34 sections; selected aids through 13; English story 1. Next correct art for 3; then 14–32 and epilogue; finish full sandhi and samasa chapter by chapter. See PROJECT_STATUS.md for precise coverage.

## v0.6 continuation (current)
- All 124 verse IDs now have a draft padaccheda in 140 anchored reading-aid records. These are manual editorial drafts, not an independently validated sandhi engine. 16 other anchors are earlier prose aids; keep these and local edits. `chapter-study.json` has one exact source-anchored prose excerpt per section, selected compounds and 66 grammatical analyses. Mark uncertain readings rather than silently emending them. The complete prose, exhaustive samasa/grammar and translations beyond story 1 remain pending.
- Interactive throne uses the exact-count master SVG, with links for each of 32 steps. Retain the empty throne and one small carved relief per step. No generated throne paintings substitute for verified geometry.
- Art 21/34 sections: prologue, stories 1–20; 1 is the diagram. New art for 3 and 14–20 consists of individually cropped panels from generated sheets, intentionally displayed at their smaller native resolution. The source quote is checked against the relevant chapter. Story 8 retains approved Vishnu iconography. Remaining 21–32 + epilogue: see ILLUSTRATION_BRIEFS.md. Replace small panels with full-resolution paintings only after review.
- Browser-local chapter notes with export/import; not encrypted, no sync, never add notes to GitHub. Browser behavior needs user testing.
- v0.6 tested integrated four-work build, source identity, 124 IDs, 121 apparatus entries, 32 distinct throne links, HTML structure and JS syntax. Browser navigation was blocked by administrator, so no end-to-end browser certification.
