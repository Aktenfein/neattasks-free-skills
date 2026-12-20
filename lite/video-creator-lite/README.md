# Video Creator Lite

## Trim a 15-second video to a three-second clip

**Before** — A local 960 × 540 SDR recording with sound. Choose the range 1.25–4.25 seconds.

**After** — A 3.00-second H.264 MP4 (663,298 bytes) with audio. The frames below show the source and an instant inside the cut. The source footage already contained the on-screen text.

![Trim a 15-second video to a three-second clip — sample input and actual export side by side](sample-result-v1.jpg)

[Download the free ZIP](https://github.com/Aktenfein/neattasks-free-skills/releases/download/free-lite-v1.0.0/video-creator-lite.zip) · [Read the skill instructions](SKILL.md) · [Inspect the script](scripts/run.py)

## Try it on your own files

You need Python 3.10+ and FFmpeg 6+ with libx264, AAC and ffprobe on PATH. Unzip the download, open a terminal in the folder containing `SKILL.md` and use a copy of your own video. Replace the sample input path and pick a fresh output name. The sample media is illustrative and is not included in the ZIP.

```sh
python scripts/run.py "input.mp4" trim.mp4 --start 1.25 --end 4.25
```

Play the first and last second. Check that the cut and sound match your intended moment.

## When to stay with Lite

Keep the free version if you already know the start and end times. Consider the [paid workflow on Agensi](https://agensi.io/skills/video-creator-studio-cut-clips-to-music-with-captions?utm_source=github&utm_medium=referral&utm_campaign=lite&utm_content=video-creator) if you need an edit with several shots, caption timing, music and four formats.

[More free tools](../../README.md) · [See the examples on NeatTasks](https://neattasks.pages.dev/skill-demos#video)
