# Fixing a subtitle overlap can make a line harder to read

Try three tiny SRT files with the free [NeatTasks Subtitle Error Scanner](https://github.com/Aktenfein/neattasks-free-skills). The [script](../../subtitle-error-scanner.py) is in the repository root. It runs locally with Python 3.10 or later using only the standard library.

The first cue ends at 2.2 seconds. The next one reads **Keep the original file safe.** That is 28 characters, including spaces and punctuation. The third cue starts at 4.0 seconds.

| Version | Second cue | Characters per second | Scanner findings for cue 2 |
|---|---|---:|---|
| [Original](01-original.srt) | 2.1 to 3.2 s | 25.5 | [Overlap and fast reading](examples/01-original/result.json) |
| [Move the start](02-no-overlap.srt) | 2.2 to 3.2 s | 28.0 | [Fast reading](examples/02-no-overlap/result.json) |
| [Allow more time](03-revised.srt) | 2.2 to 3.8 s | 17.5 | [No flags](examples/03-revised/result.json) |

Moving the start by 100 milliseconds clears the overlap but shortens reading time. With this example's limit of 20 characters per second, the line needs at least 1.4 seconds. The final version gives it 1.6 seconds and leaves 200 milliseconds before cue 3.

## Reproduce the results

Download or clone this repository. Open a terminal in `examples/overlapping-subtitles` and run these commands. On Windows, you can replace `python` with `py -3`.

```sh
python ../../subtitle-error-scanner.py 01-original.json review-1
python ../../subtitle-error-scanner.py 02-no-overlap.json review-2
python ../../subtitle-error-scanner.py 03-revised.json review-3
```

Open each new folder's `flags.csv` or `result.json`. Choose a fresh folder name every time you repeat a run. The three edits were prepared manually. The scanner only reads and reports.

## Try it with Codex

> Run ../../subtitle-error-scanner.py on the three JSON jobs. Use a fresh output directory for each. Compare the second cue's duration and reading speed across the three files. Explain why the first edit clears just one warning. Leave the SRT files untouched.

## Apply it to a real edit

Make a copy of a JSON job and set `srt` to the relative path of your own UTF-8 SRT. Choose a reading limit that fits the audience. Before extending a cue, check the voice, the next shot and the following cue in playback. Intentional overlap can be useful for simultaneous speakers. This example tests text timing only.

NeatTasks · [All 19 free tools](https://github.com/Aktenfein/neattasks-free-skills) · [Four free Lite exports](../../README.md#make-a-first-export-with-a-free-lite-skill) · [Scanner source](https://github.com/Aktenfein/neattasks-free-skills/blob/main/subtitle-error-scanner.py)

[Keep two simultaneous voices and fix the final timestamp](../../field-test/README.md#edit-subtitles) · Compare two corrected SRT files.
