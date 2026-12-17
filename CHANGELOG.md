# Changelog

## 1.6.0 - 2026-12-18

- Added Multi-Bahasa Natural Otomatis: a language command such as
  "buat versi Jepang" or "multi-bahasa: Indonesia, Korea, Mandarin"
  automatically routes registry checks, dialect defaults, native-like
  localization (never word-for-word translation), per-language x
  character Voice Bible, pronunciation lexicon, hardest-line pilot,
  per-version timing/subtitles/metadata, native-like QC, and
  ContentGuard language-version audits.
- Added the 25-language Muse voice-over registry recorded 2026-12-17
  with a production-time recheck rule, dialect defaults (en-US, Arabic
  MSA, Mandarin, Latin-American Spanish, pt-BR, and others), RTL
  Arabic/Hebrew handling, CJK phrase-based subtitle rules, and an
  explicit unsupported-language route (for example Russian) that warns
  and offers alternatives instead of silently substituting a language.
- Added cast modes for solo character, narrator only, narrator plus
  characters, ensemble, the same character across languages, child and
  animal characters, necessary-and-clear overlapping dialogue, and
  singing that follows rhythm and lip movement. Flat or robotic delivery
  on important emotion remains a blocker.
- Added `references/multi-language-natural.md`, language-version brief
  and pronunciation-lexicon templates, a worked multi-language plan
  example, `scripts/plan_language_versions.py` with PASS/WARN/FAIL
  registry validation and JSON/Markdown reports, and planner tests.
- Integrated language routing into the main workflow, intake, pipeline,
  audio-first sync, audio/subtitles, ContentGuard, five-gate QC, brief,
  Voice Bible, dialogue timing ledger, and QC report guidance.

## 1.5.0 - 2026-12-17

- Added Audio-First Natural Sync as the recommended default for narrator,
  character dialogue, singing, and lip-sync: lock a Voice Bible for the
  narrator and every character, create voice-over per character/per line
  before video, measure dialogue timing, and design storyboard, segments,
  shots, expressions, and mouth movement from the selected audio.
- Added natural intonation direction, per-line emotion/intensity labels,
  pronunciation locks, voice-consistency rules, voice-cloning permission
  boundaries, dialogue handles, J/L cuts, voice bridges, reaction/insert
  repair routes, hardest-dialogue pilot, and lip-sync blockers.
- Added `references/audio-first-natural-sync.md`, Voice Bible and dialogue
  timing ledger templates, a worked voice-timing example, and
  `scripts/plan_voice_timing.py` for timeline, pause, handle, segment, and
  voice-consistency checks with tests.
- Integrated audio-first production into the main workflow, intake,
  pipeline, storyboard, prompt compiler, stitching, audio, QC, brief, shot
  card, prompt pack, and QC report guidance.

## 1.4.0 - 2026-12-17

- Added Mode Kualitas Maksimal Terarah as the recommended quality default:
  segment duration adapts deterministically to scene type, complexity, and
  dialogue rather than being random or fixed at the backend maximum.
- Added a duration matrix targeting a 10–12 second project average, normal
  segments up to 15 seconds, and 20–30 second clips only as exceptional
  simple establishing shots.
- Added `scripts/plan_duration.py` for exact total allocation, dialogue
  minimums, batch limits, 1–3 minute production chapters, retry reserve,
  rhythm warnings, and JSON/Markdown reports.
- Added the Muse Video 2 planning profile, duration-plan template, sample
  input, planner tests, and integration into intake, pipeline, storyboard,
  backend, brief, and shot-card guidance.


## 1.3.0 - 2026-12-17

- Added mandatory external landscape research before concept lock when the
  target platform is known and search is available: query the target platform
  and relevant social media by title/hook, audience-language and English
  topic, mechanism/format, distinctive objects, and synonyms.
- Added saturation and similarity analysis for roughly 10–20 relevant
  results, green/yellow/red/grey classification, external fingerprint
  comparison, substantive differentiation planning, and a pre-upload recheck
  for fast-moving trends or changed title/thumbnail.
- Added explicit limits: no search result does not prove an idea has never
  existed, and unavailable search must be marked WARN/unverified rather than
  claimed as checked.
- Added the external landscape scan reference and template, integrated into
  the main workflow, ContentGuard audit, and fingerprint ledger.


## 1.2.1 - 2026-12-17

- Added an explicit terminology map so Indonesian and English requests for
  konten berulang/repetitive content, templat/template, generik/generic,
  duplikat/near-duplicate, reused content, produksi massal, inauthentic
  content, and low/no-value content all route to the same mandatory
  ContentGuard audit.
- Clarified in the main skill routing that scale continuity means fixed
  physical size with apparent size following camera distance, using either
  locked-plane or moving-perspective mode.


## 1.2.0 - 2026-12-17

- Added ContentGuard Universal for child, family, teen, general, and adult
  audiences across education, drama, horror, motivation, finance, gaming,
  review, reaction, commentary, compilation, music, faceless, and AI video.
- Added anti-template, generic, repetitive, duplicate, reused-content, and
  low/no-value audits with five value-add tests, content fingerprints,
  channel-level reviewer simulation, and PASS/WARN/FAIL blockers.
- Added clip/source rights workflow covering public-video misconceptions,
  permission, licenses, attribution, fair-use risk limits, music/voice,
  dubbing, remix, reupload, privacy, trademarks, AI disclosure, sponsorship,
  spam/clickbait, advertiser suitability, and appeal evidence.
- Added scale-and-perspective continuity: fixed physical size, apparent size
  by camera distance, locked-plane mode for children's education/props,
  moving-perspective mode for drama, scale bible, boundary QC, and blockers
  for sudden resizing.
- Added per-scene music cue sheet and volume guidance: plan music before
  production, adapt it per scene, then cut/duck/level it during assembly;
  dialogue remains the reference and YouTube masters start around -14 LUFS
  with true peak at or below -1 dBTP.
- Added fingerprint, source-rights, ContentGuard audit, permission-request,
  and music-cue templates; a worked ContentGuard example; and
  `audit_content_similarity.py` with cosmetic-variation and exact-duplicate
  hash detection.

## 1.1.0 - 2026-12-17

- Added mandatory naturalness and anti-ambiguity module learned from the
  hamster Short revision: object permanence, locked sets, physical contact,
  cause-and-effect movement, container/content rules, and wheel/vehicle
  synchronization.
- Dense QC contact sheets (minimum 2 fps) are now required for short videos,
  vertical drama, children's education, and prop-heavy scenes, with 4 fps
  sampling for fast or physically complex action.
- QC blockers now explicitly cover objects appearing, disappearing, moving,
  resizing, recoloring, or morphing without a visible cause, plus floating,
  sliding, sinking, and interpenetration.
- Continuity ledger, shot card, prompt pack, and QC report templates now
  carry object start/end states and a dedicated naturalness audit table.

## 1.0.0 - 2026-12-16

- Initial professional release of NextCore CineForge.
- Indonesian-first modular production pipeline for animated film, motion
  comics, vertical short drama, and code-rendered video.
- Character anchor, wardrobe variants, art bible, spatial continuity, and
  entry-change-exit continuity ledger.
- Storyboard, shared keyframes, match-cut design, editing handles, and
  hardest-scene pilot workflow.
- Prompt compilation for Muse Video, Seedance, Kling, Veo, and generic
  image/video generators with capability, region, and cost gates.
- Take management, retry budget, failure codes, and repair ladder.
- Scene stitching with transition selection, mezzanine normalization, audio
  stems, loudness control, and subtitle finishing.
- Five-gate QC: pre-generation, keyframe, clip, splice/sequence, and final.
- Local Python tools for project initialization and validation, media probing,
  QC frame extraction, technical QC, normalization, timeline assembly, and
  weighted QC scoring with blocker override.
- Templates, a pilot example, a project JSON schema, and automated tests.
