# Podcast reframing

How to turn landscape podcast footage into a 9:16 clip that follows the conversation. Steps A and B are adapted from Louise de Sadeleer's Clipify (MIT); the scripts are in `scripts/clips/`.

Working folder: the clip's folder. Assumes 1920x1080 sources. For 4K, scale to 1080p first or double every coordinate.

## A. One wide camera (everyone in one shot)

### A1. Follow the speaker (default)

1. **Mark each face.** Grab one frame from the middle of the clip and look at it. Note each person's mouth-and-chin area as `x,y,w,h`. Check by drawing the boxes:

   ```bash
   ffmpeg -ss <mid> -i clip.mp4 -frames:v 1 probe.jpg
   ffmpeg -i probe.jpg -vf "drawbox=x=LX:y=LY:w=LW:h=LH:color=cyan@0.9:t=4,drawbox=x=RX:y=RY:w=RW:h=RH:color=magenta@0.9:t=4" verify.jpg
   ```

   Adjust at most twice. Keep hands and mics out of the boxes.

2. **Who is speaking.**
   - **Best: separate mic channels.** If the DJI receiver recorded Noor and Shei on left and right channels, measure loudness per channel every 0.1 s and pick the louder one. This beats lip movement for the hosts.
   - **Otherwise: lip movement.** Measure frame-to-frame motion in each box:

     ```bash
     ffmpeg -y -i clip.mp4 -filter_complex "
     [0:v]split=2[a][b];
     [a]crop=LW:LH:LX:LY,format=gray,tblend=all_mode=difference,signalstats,metadata=mode=print:key=lavfi.signalstats.YAVG:file=L.txt[la];
     [b]crop=RW:RH:RX:RY,format=gray,tblend=all_mode=difference,signalstats,metadata=mode=print:key=lavfi.signalstats.YAVG:file=R.txt[ra]
     " -map "[la]" -f null - -map "[ra]" -f null -
     python3 scripts/clips/analyze.py L.txt R.txt 1.0 > segments.json
     ```

   The third mic (the guest's) records onboard on its own transmitter, so its audio needs lining up first with `scripts/clips/audio_align.py` (see B1).

   **Three people:** `analyze.py` takes two boxes. For three, run it pairwise or extend it to N boxes; this is the first thing to build properly once we have Episode 2 footage.

3. **Build the pan and render.** The vertical strip is 608 px wide in a 1080 px tall source. `LEFT_X = left_face_centre_x - 304` (at least 0), `RIGHT_X = right_face_centre_x - 304` (at most 1920 - 608).

   ```bash
   EXPR=$(python3 scripts/clips/build_pan.py segments.json LEFT_X RIGHT_X)
   ffmpeg -y -i clip.mp4 -filter_complex "[0:v]crop=608:1080:x='$EXPR':y=0,scale=1080:1920:flags=lanczos[v]" \
     -map "[v]" -map 0:a -c:v libx264 -preset fast -crf 20 -pix_fmt yuv420p -c:a aac -b:a 192k raw.mp4
   ```

### A2. Split screen (both faces, speaker on top)

Two 1080x960 tiles stacked. The person speaking goes on top, swapping at each speaker change. Crop about 720x640 around each face.

```
[0:v]split=2[a0][a1];
[a0]crop=720:640:LX_tile:LY_tile,scale=1080:960,split=2[lt0][lt1];
[a1]crop=720:640:RX_tile:RY_tile,scale=1080:960,split=2[rt0][rt1];
[lt0][rt0]vstack[layoutL];
[rt1][lt1]vstack[layoutR];
[layoutL][layoutR]overlay=0:0:enable='<RIGHT_SPEAKER_ENABLE>'[v]
```

`<RIGHT_SPEAKER_ENABLE>` is `between(t,a,b)+between(t,a,b)+…` over the right speaker's segments in `segments.json`.

Use split screen when the reaction matters as much as the line (a laugh, a face, a "wait, what?").

## B. One camera per person

1. Line the angles up. Export a short stretch of each camera's audio and of the main audio as raw 8 kHz mono PCM (`ffmpeg -i in -ac 1 -ar 8000 -f s16le out.pcm`), then `python3 scripts/clips/audio_align.py angle.pcm main.pcm <main_window_start_s>` prints where the angle starts in the main audio.
2. Work out who is speaking (A1 step 2).
3. Centre-crop each angle to 9:16 around the face and cut between angles at each speaker change. Hold at least 1 s per shot.

## Safe area (Instagram and TikTok)

Both platforms are 1080x1920, but their buttons cover different parts. To use one file on both:

- Keep captions, the hook title and the name card between **y = 250 and y = 1480**.
- Keep them between **x = 60 and x = 900** (the right edge holds the like, comment and share buttons).
- Nothing important in the bottom 440 px (captions and the username sit there on both apps).

The brand's caption line sits at y = 1250, which is inside this area.

## Known gaps (v1)

- Lip-movement detection is built for two faces. Three-person episodes need the N-box version.
- Separate-channel speaker detection is described here but isn't scripted yet.
- Not yet tested on real Not in my JD footage. Episode 1 ("Just us", two people) is the first test.
