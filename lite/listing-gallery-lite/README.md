# Listing Gallery Lite

## A 1600 × 1200 cover from a single photo

**Before** — One landscape WebP photograph (209,616 bytes) and the title **NERIA Noir**.

**After** — One PNG with room for the title underneath. The entire photograph stays visible, with its proportions intact.

![A 1600 × 1200 cover from a single photo — sample input and actual export side by side](sample-result-v1.jpg)

[Download the free ZIP](https://github.com/Aktenfein/neattasks-free-skills/releases/download/free-checks-2026-12-25/listing-gallery-lite-1.1.0.zip) · [Read the skill instructions](SKILL.md) · [Inspect the script](scripts/run.py)

With version 1.1.0, add `--trim-alpha` when a transparent PNG has uneven empty margins. The tool centers the visible object and keeps faint shadows. For photos, keep the default settings.

## Try it on your own files

You need Python 3.10+ and Pillow 10.1+ with FreeType. Unzip the download, open a terminal in the folder containing `SKILL.md` and use a copy of your own image. Replace the sample input path and pick a fresh output name. The sample media is illustrative and is not included in the ZIP.

```sh
python scripts/run.py "neria.webp" cover.png --title "NERIA Noir"
```

Open the PNG at thumbnail size. Confirm that the title is readable and the edges are clean.

## When to stay with Lite

Keep the free version if you need one titled 4:3 image. Consider the [paid workflow on Agensi](https://agensi.io/skills/product-listing-images-from-screenshots-and-photos?utm_source=github&utm_medium=referral&utm_campaign=lite&utm_content=listing-gallery) if you need square and wide covers as well as three detail images.

[More free tools](../../README.md) · [See the examples on NeatTasks](https://neattasks.pages.dev/skill-demos#gallery)

[See how to isolate one missing product photo in a CSV](../../field-test/README.md#prepare-a-product-gallery) · Includes the original catalog, the export log and a one-row retry file.
