# विक्रमार्कचरित्रम् — agent handoff

Permanent repo: F:/github/kavya-study. Read root AGENTS.md and vikramarka/PROJECT_STATUS.md first. This is one module of the shared library alongside Kumārasambhava and Meghadūtam. Never overwrite their data, private sources, notes, or rights approvals.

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
