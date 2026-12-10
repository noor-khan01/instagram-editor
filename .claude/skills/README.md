# Project skills

Claude Code loads these automatically when it works in this repo.

## HyperFrames (HeyGen)

HTML-to-video skills from [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes), Apache 2.0 (licence in `HYPERFRAMES-LICENSE`), copied at commit `6f6448f485bf2d1d40f91e0e4580f519ae13808b`. The reel editor's polish step renders its captions and graphics with HyperFrames, so these make sure every session has them.

| Skill | What it's for in Not in my JD reels |
|---|---|
| `hyperframes` | The core: make, edit and render any video from HTML. Read first. |
| `hyperframes-cli` | The `npx hyperframes` commands: preview, check, render. |
| `hyperframes-registry` | About 450 ready-made blocks: captions, titles, lower thirds, transitions. |
| `media-use` | Transcripts, sound effects, colour grades, music. Free local tools by default. |

Left out on purpose (not needed for podcast clips): figma, remotion-to-hyperframes, reverse-any-video, slideshow, style-sampling. Add them with `npx skills add heygen-com/hyperframes` if ever wanted.

**Needs:** Node and ffmpeg (already part of the reel editor setup). No account or key for the basics. Optional keys unlock extras: `HEYGEN_API_KEY` (avatars, voices, generated video), `ELEVENLABS_API_KEY` (tighter transcripts, voice), `GEMINI_API_KEY` (music).

**Usage note:** the first time the skill runs, it asks before sending HeyGen a short usage note. Say no to skip it.

**Updating:** re-copy `skills/<name>` from the HyperFrames repo and update the commit above.
