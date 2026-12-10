# Credits

This project combines and adapts code from two MIT-licensed projects. Their licences are kept in `third_party_licenses/` and still apply to the code taken from them.

| From | Author | Version copied | What we use |
|---|---|---|---|
| [claude-reel-editor](https://github.com/nicolapocock/claude-reel-editor) | Nicola Pocock (@getgitgirl) | `c6939d937900e321cb0c74000457c975dab5f425` | `skills/not-in-my-jd-reels/scripts/` (except `clips/` and `spellings.py`; `transcribe.py` now applies the spelling list), `review/`, `references/` (except `podcast.md`), `tests/`. `references/polish.md` is her original edit steps. |
| [Clipify](https://github.com/louisedesadeleer/clipify) | Louise de Sadeleer | `5f6b75e6c0bfdce3cc9c78b850a67e23d65d9783` | `skills/not-in-my-jd-reels/scripts/clips/` (analyze.py, build_pan.py, build_ass.py, audio_align.py). `references/podcast.md` adapts her reframing steps. |

New for Not in my JD: `scripts/spellings.py` and `brand/spellings.json` (caption spelling list), `SKILL.md` (the podcast pipeline), `brand/`, `references/podcast.md` (podcast reframing, safe area, three-person notes) and this README.

The HyperFrames skills in `.claude/skills/` (hyperframes, hyperframes-cli, hyperframes-registry, media-use) are from [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) by HeyGen, Apache 2.0, unchanged. Licence: `.claude/skills/HYPERFRAMES-LICENSE`.
