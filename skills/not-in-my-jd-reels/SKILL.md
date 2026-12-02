---
name: not-in-my-jd-reels
description: Use when Noor or Shei drop in a Not in my JD podcast episode (or a raw clip from one) and want reels or TikToks from it - "make reels from this episode", "find the best moments", "clip this", "turn this into a TikTok", "edit this reel". Also for "set up my brand" and for covers ("make a cover", "open my thumbnail studio").
---

# Not in my JD reels

Turns a filmed podcast episode into finished vertical clips for Instagram and TikTok, in the Not in my JD look.

The pipeline has two halves:

1. **Find and frame** (steps 1 to 4): read the whole episode, suggest the best moments, cut them, and reframe the landscape footage to 9:16 so whoever is talking is on screen. Built on Louise de Sadeleer's Clipify.
2. **Polish** (step 5): clean the audio, trim the ums, add captions, a hook title and graphics in the brand, get approval on the review page, then render and check. Built on Nicola Pocock's claude-reel-editor. Full steps in `references/polish.md`.

Workspace: `~/reels/` unless `REELS_HOME` is set. Each episode gets `~/reels/<yyyy-mm-dd>-ep<N>-<short-name>/`, and each clip gets its own folder inside it.

## Step 0: brand file

- No `~/reels/brand.json`? Copy `brand/brand.json`, `brand/brand.md` and `brand/spellings.json` from this skill into `~/reels/`, show the person the short summary at the top of `brand.md` and ask "anything to change?". Only run the full interview in `references/setup-interview.md` if they want to start from scratch.
- Brand fonts: download Playfair Display and DM Sans from Google Fonts into `~/reels/fonts/` (file names as in `brand.json`).
- Read `brand.md` and `brand.json` in full before every edit. Their rules win over your taste.
- Run `bash scripts/doctor.sh` once per machine.

## Step 1: what came in

Ask, if it isn't obvious from the files:

- **Episode number and guest** (name, job title, company), for the name card. Never guess a guest's details.
- **Spellings.** Add the guest's name, their company and any product names to `~/reels/spellings.json` (copy `brand/spellings.json` there the first time). The transcriber fixes these automatically, so captions spell "Not in my JD", "Shei", "PMM" and the guest's name right. Anything it still gets wrong is fixed on the review page and then added to the list.
- **Camera setup.** One wide shot of everyone, or one camera per person? See `references/podcast.md`.
- **Audio.** The DJI Mic 2 receiver can record each mic on its own channel, which makes "who is speaking" far more reliable than reading lip movement. Use separate tracks when they exist.

Copy files into the episode folder. Never edit the originals.

## Step 2: find the moments

Clean the audio first (`bash scripts/clean_audio.sh <episode> episode_voice.wav`, add `--denoise` for a noisy room), then transcribe the full episode once (`python3 scripts/transcribe.py <episode> episode_transcript.json`). With an ElevenLabs key in `~/.config/reels/.env` the word timing is tighter (captions land exactly on the word); without one, local Whisper is free but can drift about 0.3 s. Then read it and propose **5 clips** (`brand.json` `podcast.clips_per_episode`), each **20 to 60 s**, as a numbered list:

`[start - end] working title · why it works · which pillar`

What makes a Not in my JD clip:

- **Same title, different job:** moments where the guest's job is obviously not what the title says.
- **Not in my JD stories:** "and then I was suddenly the one doing…", the task nobody owns.
- **Is this PMM's job?** Quick-fire answers, disagreements, a firm "no".
- **Quotable lines:** one sentence that stands on its own and that someone in Product would send to a colleague.
- **Laughs and reactions:** a reversal, a pause, the hosts cracking up.

Each clip must make sense with no context, and open on a line that works as a hook (a question, a strong claim, or a surprise). Skip anything the guest might regret, anything naming a company negatively, and anything confidential. Wait for their pick before cutting.

## Step 3: cut

For each chosen clip, trim with a little air either side (`ffmpeg -ss <start> -t <dur> -i <episode> -c copy`). Re-encode if the cut must be frame-accurate. Before going further, grab a frame at the start, middle and end and look: everyone in shot, no one mid-sip, no camera wobble.

## Step 4: reframe to 9:16

Follow `references/podcast.md`:

- **One wide camera:** follow whoever is speaking with hard cuts (default, `brand.json` `podcast.reframe: "follow-speaker"`), or a stacked split screen when a reaction matters as much as the line.
- **One camera per person:** sync the angles (`scripts/clips/audio_align.py`) and switch angle on each speaker change.

Speaker changes shorter than 1 s stay on the previous speaker. Save the result as `raw.mp4` in the clip's folder. That file is the input to step 5.

## Step 5: polish

Run steps 1 to 8 of `references/polish.md` on the clip folder (transcribe, clean audio, review page, tighten and cut, captions and graphics, render, QA, deliver). Podcast-specific changes:

- **No rough-cut of whole lines.** The moment is already chosen, so the review page is mainly for trimming ums, fixing captions and checking graphics.
- **Guest name card** (`podcast.guest_card`): the first time the guest speaks, show name and "job title, company" in DM Sans on paper #F3EAD2 with oxblood text, lower third, about 3 s. Never on the hosts.
- **Hook title** in the first 2 s, max ~10 characters per line, 2 to 3 lines.
- **Graphics stay minimal.** Faces carry a podcast. Only add a card when a line names something worth showing.
- **End card:** the CTA from `brand.md`.

## Step 6: exports

Both platforms take 1080x1920, but their buttons and captions cover different areas. Keep captions and the name card inside the safe area in `references/podcast.md` so one file works for both. Deliver as `<episode> - <clip title>.mp4`. Then offer a caption for each platform in Noor's voice (Instagram: @notinmyjdpodcast, TikTok: @notinmyjd), and a cover from the thumbnail studio.

## When they correct something

Add it to `~/reels/brand.md` under "Rules" straight away, so it's right next time.
