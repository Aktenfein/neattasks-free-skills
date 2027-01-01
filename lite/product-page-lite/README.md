# Product Page Lite

## Review a product page offline

**Before** — One photo, the name **NERIA Noir** and one sentence of sample copy.

**After** — One standalone HTML file (280,362 bytes). It contains the photo and copy and opens locally. There is no checkout.

![Review a product page offline — sample input and actual export side by side](sample-result-v1.jpg)

[Current ZIP 1.2.0](../../downloads/product-page-lite.zip) · [Earlier ZIP 1.0.0](https://github.com/Aktenfein/neattasks-free-skills/releases/download/free-lite-v1.0.0/product-page-lite.zip) · [Read the skill instructions](SKILL.md) · [Inspect the script](scripts/run.py)

## Make a page without Python

Extract the current ZIP. Open WORKSPACE.html in desktop Chrome or Edge, choose your first photo, enter your own name for the product and description, then select **Check and save HTML**. The first image is checked in your browser and embedded with its metadata. Save under a fresh filename and inspect the page offline.

## Use the Python command

You need Python 3.10+. Unzip the download, open a terminal in the folder containing `SKILL.md` and use a copy of your own image. Replace the sample input path and pick a fresh output name. The sample media is illustrative and is not included in the ZIP.

```sh
python scripts/run.py "neria.webp" preview.html --title "NERIA Noir" --text "Amber glass, a gold cap and a warm, smoky finish."
```

Open the page offline and narrow the window. Check the headline, image and embedded photo metadata before sharing.

## When to stay with Lite

Keep the free version if you want to check one product photo with copy. Consider the [paid workflow on Agensi](https://agensi.io/skills/product-page-studio-build-a-responsive-store-landing-page?utm_source=github&utm_medium=referral&utm_campaign=lite&utm_content=product-page) if you need multiple images, variants and availability states.

[More free tools](../../README.md) · [See the examples on NeatTasks](https://neattasks.pages.dev/skill-demos#page)
