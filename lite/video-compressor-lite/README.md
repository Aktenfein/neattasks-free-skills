# Video Compressor Lite

## Does the exported MP4 actually fit?

**Before** — A 15-second SDR clip with audio (4,060,537 bytes) and a 2.5 MB upload limit.

**After** — A checked MP4 of 2,116,667 bytes with 15.00 seconds and audio. The stills show the same moment. This is one example. Compression is lossy and some clips need a larger limit.

![Does the exported MP4 actually fit? — sample input and actual export side by side](sample-result-v1.jpg)

[Download the free ZIP](https://github.com/Aktenfein/neattasks-free-skills/releases/download/free-updates-v1.1.0/video-compressor-lite-1.1.0.zip) · [Read the skill instructions](SKILL.md) · [Inspect the script](scripts/run.py)

## Try it on your own files

You need Python 3.10+ and FFmpeg 6+ with libx264, AAC and ffprobe on PATH. Unzip the download, open a terminal in the folder containing `SKILL.md` and use a copy of your own video. Replace the sample input path and pick a fresh output name. The sample media is illustrative and is not included in the ZIP.

```sh
python scripts/run.py "input.mp4" small.mp4 --mb 2.5
```

Confirm the file is at most 2,500,000 bytes and play it through. An overshoot stops the export. Try a higher limit or a shorter clip.

## Which language did the export keep?

Version 1.1.0 follows the single default audio track, even when it comes second. With several tracks and no clear default, the tool stops. Inspect the audio streams first. To choose the second audio stream explicitly, run the second command with a fresh output name.

```sh
ffprobe -v error -select_streams a -show_entries stream_tags=language:stream_disposition=default -of json "input.mp4"
python scripts/run.py "input.mp4" chosen.mp4 --mb 5 --audio-track 2
```

Count only audio streams, starting at one. The MP4 contains at most one. Listen to the result since a language label can be wrong.

## When to stay with Lite

Keep the free version if one pass on a single file does the job. Consider the [paid workflow on Agensi](https://agensi.io/skills/compress-video-to-a-target-file-size-in-mb?utm_source=github&utm_medium=referral&utm_campaign=lite&utm_content=video-compressor) if you regularly deliver folders of clips or need several limits and a comparison report.

[More free tools](../../README.md) · [See the examples on NeatTasks](https://neattasks.pages.dev/skill-demos#compress)
