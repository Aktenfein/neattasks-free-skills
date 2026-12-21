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

The free [Subtitle Error Scanner](../subtitle-error-scanner.py) flags the overlap and the fast line in its [report](subtitles/scan.json). The paid Caption Repair Kit uses the supplied clip length to check the ending too. We reviewed the proposed edits before saving a separate copy. All four lines keep their wording. If speakers intentionally talk over each other, keep the overlap.

**Compare the files** · [Original](subtitles/original.srt) · [Repaired copy](subtitles/repaired.srt) · [Change log](subtitles/changes.json) · [Interactive comparison and $6 option](https://neattasks.pages.dev/skill-demos?utm_source=github&utm_medium=referral&utm_campaign=field_test&utm_content=subtitle#captions)

## Prepare a product gallery

Open the [three-row catalog](gallery/catalog.csv). Which item should stay out of the store? Check your answer against the [export log](gallery/manifest.csv). The missing travel photo is deliberate.

For a single item, [Listing Gallery Lite](../lite/listing-gallery-lite/README.md) makes [one 4:3 cover](gallery/one-cover.jpg) from [this photo](gallery/bottle.jpg). For a batch, we ran the same catalog through the paid Listing Gallery Studio 2.0. Two items produced six PNGs each. The third got a warning and no images. The log shows local paths from the original run. The review sheets below show all twelve results at preview size.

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
