# काव्याध्ययनम् — editorial rules
- Purpose: personal literary study, Sanskrit-first, not bulk AI-generated commentary.
- Preserve original manuscript text, anvaya, notes, highlights, images and order; corrections are separate, documented and reviewable. Original DOCX is the source of record.
- The original illustrations are part of the author's interpretation. Reuse when rights permit. If replacement is necessary, prefer openly licensed equivalent or an independently composed faithful alternative preserving subject, visual idea, mood and relevant details. Never remove original files or silently substitute. Avoid copying protected stock compositions. Label new images and separate natural evidence from poetic/mythological interpretation.
- Keep private material and all rights-unverified images outside public distribution. The local reader requires private/; never publish it as Pages root or force-add private files. Public export uses docs/ and only cleared assets and permission-reviewed class notes.
- Mallinātha's सञ्जीविनी must be source-transcribed with edition/page provenance. Never invent commentary. Separate quotations, student/class notes, modern explanation and AI drafts.
- Use stable identifiers KS-01-001 etc. Keep source records immutable; normalized edited text in separate fields. Sanskrit grammatical labels; English optional. Use no em dashes in newly authored Sanskrit prose.
- Add only one small reviewed batch at a time. Update PROJECT_STATUS.md before ending work. Prefer reusable data and static HTML. Future grammar, metre, transliteration and search engines may be integrated after the reader is stable.

- English content, including Kale’s translation, complete English notes, and English translations of Mallinātha, must be closed dropdowns by default; Sanskrit-first study interface.
- रसभावविवेचनम्, ध्वनिविवेचनम्, अलङ्कारविवेचनम् separate. Cite actual primary text locations, preserve variant readings, and mark named scholar views vs editorial readings. Never force rasa or dhvani classification onto each verse. Distinguish mood, bhāva, rasa, foreshadowing and technical dhvani. Record prabandha-level rasa as well as verse-level analysis.
- Use restrained Indian lotus/manuscript ornament without replacing or altering original images.

### Digital commentary sources
Use `private/mallinatha-import.js` as an uncollated imported witness, never as a verified edition. Keep raw source and revision under `private/sources`; preserve Wikisource attribution/license. Do not overwrite user notes, silently correct readings, or attribute editorial English to Kale. All English study sections remain collapsed by default. Separate rasa/dhvani hypotheses from traditional authorities.

### Permanent project layout
Keep F:\github\kavya-study as the permanent project root; do not create a new versioned folder for each update. Private data and archival material stay under private/. Future patches must preserve locally imported commentary, private/sources, original images and user edits. Use GitHub Pages main /docs only after build and manual Git/content review.

### Public export (v0.4)
- `build-site.py` exports explicit fields into generated docs/; never copy private/ wholesale. Default: no images, class notes, raw source links or imported commentary. Approval config is private/public-release.json. Preserve it on updates. Public drafts retain source links and status. All English scholarly sections stay closed initially.
- `publish-site.py` checks Git paths/history, but manual privacy and rights review remains mandatory. Never force push. The public reader uses the same template as local; if it changes, update and test render_public.


## v0.5 — Author’s study notes (2026-12-11)
The user approves publication of their original study notes as a separate section, स्वाध्यायटिप्पण्यः (Author’s Study Notes). Keep them verbatim, clearly distinguished from Mallinātha, Kale, and new editorial analysis. The first 16 verses’ original notes are published by default, uncollated, in a closed dropdown. Set `publish_pilot_author_notes` to `false` in `private/public-release.json` to disable automatic pilot notes; explicit `approved_notes` overrides remain supported. Review future verse notes before export, especially English or third-party excerpts. Original images are preferred. No watermark is not evidence of permission; the existing rights/attribution gate remains unchanged. Preserve original images privately and use licensed equivalents or independently composed illustrations when needed.
