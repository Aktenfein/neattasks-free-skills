# Would you ship this file?

We make NeatTasks. We’re looking for two or three editors and shop owners to try a small job with our sample files. Choose a job you actually do. You can compare the results here without installing or buying anything.

[Edit subtitles](#edit-subtitles) · [Prepare a product gallery](#prepare-a-product-gallery) · [Leave feedback](https://github.com/Aktenfein/neattasks-free-skills/issues)

## Edit subtitles

The video ends at six seconds. Open the [original SRT](subtitles/original.srt) and decide which timestamps you would change. Which line still needs a human edit?

| Cue | Original end | Repaired end | Reason |
| --- | --- | --- | --- |
| 1 | 1.600 s | 1.500 s | The next line starts at 1.500 s. |
| 3 | 4.000 s | 4.000 s | The viewer has one second to read 61 characters. An editor needs to shorten the line or give it more time. |
| 4 | 6.120 s | 6.000 s | The original caption ran past the cut. |

The free [Subtitle Error Scanner](../subtitle-error-scanner.py) flags cues 1, 2 and 3. Open the [scan report](subtitles/scan.json) and the [overlap pair](subtitles/overlaps.csv) together.

| Cues | Shared time | What to listen for |
| --- | --- | --- |
| 1 + 2 | 1.500–1.600 s (100 ms) | If the first voice stops as the second begins, end cue 1 at 1.500 s. Leave cue 2 in sync. If both speakers are audible, keep the overlap. |

Run `python subtitle-error-scanner.py field-test/subtitles/job.json fresh-scan` from the repository root. Compare `fresh-scan/result.json` with the report above. Run the same check on the repaired copy and only cue 3 should remain flagged.

The paid Caption Repair Kit uses the supplied clip length to check the ending too. We reviewed the proposed edits before saving a separate copy. All four lines keep their wording. If speakers intentionally talk over each other, keep the overlap.

**Compare the files** · [Original](subtitles/original.srt) · [Repaired copy](subtitles/repaired.srt) · [Change log](subtitles/changes.json) · [Interactive comparison and $6 option](https://neattasks.pages.dev/skill-demos?utm_source=github&utm_medium=referral&utm_campaign=field_test&utm_content=subtitle#captions)

### How to fix an SRT that runs past the video without cutting a second speaker

Look at [the version with simultaneous voices](subtitles/keep-overlap.srt). The first two cues still overlap by 100 ms. Only cue 4 changes. Here's how to get that result by hand.

1. Listen to the cut. For this example, assume both voices are audible from 1.500 to 1.600 seconds. Keep those timings.
2. Open the original in a text editor. In cue 4, change `00:00:06,120` to `00:00:06,000`. Save a UTF-8 copy with an SRT extension.
3. [Check both versions in your browser](https://neattasks.pages.dev/srt-checker?utm_source=github&utm_medium=referral&utm_campaign=field_test&utm_content=voices#overlap-example). Enter 6 seconds as the runtime. An overlap is expected here. Shorten cue 3 with the speaker’s meaning in mind.

For an occasional fix, that’s all you need. We made the second copy with the paid Caption Repair Kit using `--keep-overlaps` and a six-second duration. That option keeps **all** overlaps. It makes sense when you need a review log and a separate output file.

## Prepare a product gallery

Open the [three-row catalog](gallery/catalog.csv). Which item should stay out of the store? Check your answer against the [export log](gallery/manifest.csv). The missing travel photo is deliberate.

For a single item, [Listing Gallery Lite](../lite/listing-gallery-lite/README.md) makes [one 4:3 cover](gallery/one-cover.jpg) from [this photo](gallery/bottle.jpg). For a batch, we ran the same catalog through the paid Listing Gallery Studio 2.0. Two items produced six PNGs each. The third got a warning and no images. The log shows local paths from the original run. The review sheets below show all twelve results at preview size.

### How to retry just one product after a missing photo

1. Filter the [log](gallery/manifest.csv) for `check`. The travel edition is N-03. Check the original CSV for that exact SKU. Keep leading zeros.
2. Compare [retry.csv](gallery/retry.csv) with the full catalog. It contains the same header and just N-03. The folder needs `travel.jpg`, `blossom.jpg` and `coast.jpg`. The travel photo is intentionally absent. Don't substitute a different item.
3. Supply the correct photo before retrying. Save the result to a separate folder. Open every image at full size and check the title and crop before sharing.

If you only need one title image, [make it in the free cover tool](https://neattasks.pages.dev/product-image-maker?utm_source=github&utm_medium=referral&utm_campaign=field_test&utm_content=missing_photo#batch-example). The paid batch workflow makes sense when you need multiple image formats and a record of what to retry.

### SOLA · Morning Cream

![SOLA review sheet with three cover sizes and three detail images](gallery/S-01.jpg)

### NERIA · Eau de Parfum

![NERIA review sheet with three cover sizes and three detail images](gallery/N-02.jpg)

[Compare layouts and see the $8 option](https://neattasks.pages.dev/skill-demos?utm_source=github&utm_medium=referral&utm_campaign=field_test&utm_content=gallery#gallery)

## Run a free example locally

Use the [repository ZIP](https://github.com/Aktenfein/neattasks-free-skills/archive/refs/heads/main.zip) or a local clone. From the extracted repository root with Python 3.10 or later, choose one command. The gallery also needs Pillow 10.1 or later with FreeType. Use a fresh destination each time.

    python subtitle-error-scanner.py field-test/subtitles/job.json review-01
    python lite/listing-gallery-lite/scripts/run.py field-test/gallery/bottle.jpg cover.png --title "NERIA"

The paid examples show actual outputs. Caption Repair Kit requires Python 3.10 or later. Listing Gallery Studio uses Node.js 22.12+ and Sharp 0.35.x with Pango. These examples do not include either paid program.

## Tell us where you got stuck

What would you normally use for this task? Would you keep the free result, pay for the extra step or stick with your current approach? One specific reason helps. Please use only the demo files and keep personal information and client material out of public comments.
