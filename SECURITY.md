# Security and Safe Operation

## Script boundary

The bundled Python scripts use only the Python standard library and local
`ffmpeg`/`ffprobe` executables. They do not make network requests, read API
keys, upload media, or access account credentials. External generation is
performed only through a separately authorized Muse tool, connector, browser
session, or provider account.

## Cost and account safety

- Preview the number of image, video, voice, and music generations before a
  paid batch.
- Never treat a general instruction to continue as approval for a new paid
  batch, a new provider, or a larger budget.
- Do not place passwords, API keys, session tokens, or private account data in
  prompts, project JSON, QC reports, filenames, or Git repositories.
- Keep provider credentials in the provider or Muse secure-entry flow.

## Media and rights

- Use original characters or assets the user has permission to use.
- Record the source and license of music, fonts, voices, images, and footage.
- Do not claim that a generated face, voice, or character is a real person
  unless identity and consent have been established.
- Review generated text, logos, watermarks, and background artwork before
  publication.

## Local files

- Scripts accept explicit input and output paths and use argument arrays for
  subprocess calls.
- Review output paths before overwriting an existing master.
- Keep raw takes, mezzanine files, QC frames, and final masters separate.
- Do not commit generated media, provider downloads, or private project data
  unless the repository owner explicitly intends to publish them.
