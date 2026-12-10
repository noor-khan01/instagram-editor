# Instagram editor

Noor's reel editor for the Not in my JD podcast. You drop in a filmed episode, and Claude finds the best moments, crops them to vertical so whoever is talking is on screen, cleans them up and adds captions in the Not in my JD look. You approve every clip before it renders, and the same file works on Instagram and TikTok.

> **Status: first draft.** The pieces come from two tools that already work, joined together for a podcast. It hasn't been tested on Not in my JD footage yet. Episode 1 is the first test.

## How it works

1. **Drop in the episode.** Tell Claude: "make reels from this episode" and give it the file(s).
2. **Pick the moments.** Claude reads the whole episode and suggests 5 clips (20 to 60 seconds each), with why each one works and which pillar it fits. You choose.
3. **Vertical, following the conversation.** Each clip is cropped from landscape to 9:16, cutting to whoever is speaking. You can ask for a split screen when the reaction matters as much as the line.
4. **Polish.** The audio is cleaned and the ums trimmed. Captions go on word by word, spelled right from a word list of names and show words (Not in my JD, Shei, PMM, each guest's name), and anything still wrong is a tap to fix on the review page. There is also a hook title in the first 2 seconds, the guest's name card and the end card.
5. **Approve.** A private review page lets you trim words, fix captions and check graphics before anything renders.
6. **Post.** The finished 1080x1920 MP4 lands in `Movies/Not in my JD reels`, with a caption drafted for Instagram and one for TikTok.

## What you need

- A Mac with the Claude desktop app (Code tab) on a paid Claude plan
- Homebrew, then `brew install ffmpeg node`
- Python 3 with Whisper and numpy: `pip3 install openai-whisper numpy`
- About 10 GB free, plus room for the episode footage
- The brand fonts (Playfair Display and DM Sans, both free from Google Fonts)

Then in Claude Code:

```
install the not-in-my-jd-reels skill from github.com/noor-khan01/instagram-editor and the hyperframes skills it needs (npx skills add heygen-com/hyperframes), then run its doctor check
```

## What's in here

```
skills/not-in-my-jd-reels/
  SKILL.md                 the whole process, step by step
  brand/                   the Not in my JD brand file (draft, to confirm)
  references/podcast.md    cropping to vertical and following the speaker
  references/polish.md     clean, cut, caption, render, check
  references/…             review page, setup questions, CapCut (optional)
  review/                  the review page
  scripts/                 audio clean-up, transcription, cutting, captions, render, checks
  scripts/clips/           speaker timeline, pan, caption and audio-sync helpers
```

## Still to do

- Test on Episode 1 and tune the moment-finding
- Speaker detection from separate DJI mic channels (more reliable than lip movement)
- Three-person episodes (host, host and guest)
- Confirm the brand file, CTA and caption style with Shei

## HyperFrames skills

The captions and graphics are rendered with HeyGen's HyperFrames. Its skills are in `.claude/skills/`, so Claude Code picks them up automatically in this repo. See [.claude/skills/README.md](.claude/skills/README.md) for what each one does and the optional keys.

## Credits

Built on two open-source projects, both MIT licensed:

- [Clipify](https://github.com/louisedesadeleer/clipify) by Louise de Sadeleer: finding moments in long videos and the speaker-following crop
- [claude-reel-editor](https://github.com/nicolapocock/claude-reel-editor) by Nicola Pocock (@getgitgirl): audio clean-up, cutting, branded captions and graphics, the review page and the thumbnail studio

Details and licences in [CREDITS.md](CREDITS.md).
