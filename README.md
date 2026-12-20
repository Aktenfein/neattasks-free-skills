# NeatTasks · Free local skills

Check captions, inventory exports and media before handing them off. The original fifteen checks run locally with a short Python command. Each of those fifteen ZIPs includes a `SKILL.md` for Codex or a compatible agent, a readable script and a sample job or local sample generator.

[Video, audio, image and analytics checks](#ten-more-free-checks) · [All releases](https://github.com/Aktenfein/neattasks-free-skills/releases)

## Make a first export with a free Lite skill

Open a skill name below for the input, the actual result, a command you can copy and a check to run before sharing.

These four additional tools work locally. Use a copy of your own media. No sign-in, external API key or watermark is required by these scripts.

[Try the interactive examples](https://neattasks.pages.dev/skill-demos) to compare a first export with the full workflows.

| Skill and example | Download | Result | Requirements | Optional paid workflow |
| --- | --- | --- | --- | --- |
| [Product Page Lite](lite/product-page-lite/README.md) | [ZIP](https://github.com/Aktenfein/neattasks-free-skills/releases/download/free-lite-v1.0.0/product-page-lite.zip) | Turn a local photo and copy into a standalone HTML preview. | Python 3.10+ | [Variants and stock states](https://agensi.io/skills/product-page-studio-build-a-responsive-store-landing-page?utm_source=github&utm_medium=referral&utm_campaign=lite&utm_content=product-page) |
| [Video Creator Lite](lite/video-creator-lite/README.md) | [ZIP](https://github.com/Aktenfein/neattasks-free-skills/releases/download/free-lite-v1.0.0/video-creator-lite.zip) | Cut one SDR clip by start and end time. | Python 3.10+, FFmpeg 6+ | [Music, captions and four formats](https://agensi.io/skills/video-creator-studio-cut-clips-to-music-with-captions?utm_source=github&utm_medium=referral&utm_campaign=lite&utm_content=video-creator) |
| [Listing Gallery Lite](lite/listing-gallery-lite/README.md) | [ZIP](https://github.com/Aktenfein/neattasks-free-skills/releases/download/free-lite-v1.0.0/listing-gallery-lite.zip) | Make a titled 1600 × 1200 PNG from one photo. | Python 3.10+, Pillow 10.1+ | [Six images and a review page](https://agensi.io/skills/product-listing-images-from-screenshots-and-photos?utm_source=github&utm_medium=referral&utm_campaign=lite&utm_content=listing-gallery) |
| [Video Compressor Lite](lite/video-compressor-lite/README.md) | [ZIP](https://github.com/Aktenfein/neattasks-free-skills/releases/download/free-lite-v1.0.0/video-compressor-lite.zip) | Check that a single-pass MP4 fits an upload cap. | Python 3.10+, FFmpeg 6+ | [Batch exports, size retries and comparison reports](https://agensi.io/skills/compress-video-to-a-target-file-size-in-mb?utm_source=github&utm_medium=referral&utm_campaign=lite&utm_content=video-compressor) |

1. Download one ZIP and unpack it to a new folder. Read the included `SKILL.md` before running the script. You can also copy the folder containing that file to `~/.codex/skills/` without replacing an installed skill.
2. Run `python --version` in a terminal. On Windows try `py -3` if needed. Video tools also require `ffmpeg -version` and `ffprobe -version` with H.264 and AAC encoding. Listing Gallery Lite uses Pillow with FreeType.
3. From inside the unpacked skill folder run the command in `SKILL.md`, using your own local file and a new output name. For example, with Product Page Lite and a local photo you can run

```sh
python scripts/run.py "photo.jpg" "preview.html" --title "Field mug" --text "A small stoneware cup."
```

Open the file locally to check it. The embedded photo includes any original metadata. To report a problem, [open an issue](https://github.com/Aktenfein/neattasks-free-skills/issues) with your tool version, expected result and a synthetic example. Please leave out customer data, personal files and credentials.

## Two examples you can inspect before installing anything

| Problem | What to look for |
| --- | --- |
| [Why is a subtitle harder to read after fixing an overlap?](examples/overlapping-subtitles/) | Moving a cue by 100 ms fixes the overlap but raises its reading speed to 28 characters per second. [Download all three SRT files, the scanner and reports](https://github.com/Aktenfein/neattasks-free-skills/releases/download/srt-overlap-example-v1.0.0/overlapping-subtitles.zip). |
| [Is a repeated SKU a duplicate?](examples/inventory-locations/) | Compare the same SKU at two stores with two counts at one store. See why a blank quantity needs different treatment from zero. |

Each example includes the exact inputs, commands and results. The Python scripts run on your machine with no account or API key.

## Download a skill

Choose **ZIP** for the tool you need. Extract it and open the included `SKILL.md` in your agent, or run the Python script locally. All tools require Python 3.10 or later.

| Skill source | Download | Input | Result | Requirements beyond Python |
| --- | --- | --- | --- | --- |
| [Subtitle Error Scanner](subtitle-error-scanner.py) | [**ZIP**](https://github.com/Aktenfein/neattasks-free-skills/releases/download/subtitle-error-scanner-v1.0.0/subtitle-error-scanner.zip "Download Subtitle Error Scanner") | UTF-8 SRT | Cue numbers, overlaps and readability flags | None |
| [Shopify CSV Health Check](shopify-csv-health-check.py) | [**ZIP**](https://github.com/Aktenfein/neattasks-free-skills/releases/download/shopify-csv-health-check-v1.0.0/shopify-csv-health-check.zip "Download Shopify CSV Health Check") | Stock counts by SKU and location | Source records for duplicate keys and suspect counts | None |
| [Video Timestamp Planner](video-timestamp-planner.py) | [**ZIP**](https://github.com/Aktenfein/neattasks-free-skills/releases/download/video-timestamp-planner-v1.0.0/video-timestamp-planner.zip "Download Video Timestamp Planner") | Named clip ranges and duration | A cut list and overlap review | None |
| [Video Resolution Checker](video-resolution-checker.py) | [**ZIP**](https://github.com/Aktenfein/neattasks-free-skills/releases/download/video-resolution-checker-v1.0.0/video-resolution-checker.zip "Download Video Resolution Checker") | 1–300 video files | Dimensions, orientation, aspect ratio, codec and FPS | ffprobe |
| [Product Image Size Analyzer](product-image-size-analyzer.py) | [**ZIP**](https://github.com/Aktenfein/neattasks-free-skills/releases/download/product-image-size-analyzer-v1.0.0/product-image-size-analyzer.zip "Download Product Image Size Analyzer") | 1–500 photos | A CSV sorted by bytes with size warnings | Pillow 10.1+ |

You can also download [the five original skills together](neattasks-free-skills.zip) or browse the [individual releases](https://github.com/Aktenfein/neattasks-free-skills/releases) for setup notes and examples.

## Ten more free checks

Use these independently. The final column links to optional paid NeatTasks products on Agensi. No account or purchase is required to run the checks.

| Source and instructions | Download | What it checks | Beyond Python | Optional paid workflow |
| --- | --- | --- | --- | --- |
| [YouTube Chapter Timestamp Checker](checks/chapter-list-check) | [ZIP](https://github.com/Aktenfein/neattasks-free-skills/releases/download/free-checks-v1.0.0/chapter-list-check.zip) | Test the zero start | — | [Create chapter exports](https://agensi.io/skills/youtube-chapters-from-csv-with-webvtt-and-ffmetadata?utm_source=github&utm_medium=referral&utm_campaign=free_checks&utm_content=chapter-list-check) |
| [Subtitle Glossary and Brand Name Finder for SRT](checks/subtitle-term-finder) | [ZIP](https://github.com/Aktenfein/neattasks-free-skills/releases/download/free-checks-v1.0.0/subtitle-term-finder.zip) | Match glossary entries to SRT cues | — | [Repair subtitle overlaps](https://agensi.io/skills/fix-overlapping-subtitles-in-srt-and-webvtt-files?utm_source=github&utm_medium=referral&utm_campaign=free_checks&utm_content=subtitle-term-finder) |
| [WAV Loop Boundary Checker](checks/audio-loop-boundary) | [ZIP](https://github.com/Aktenfein/neattasks-free-skills/releases/download/free-checks-v1.0.0/audio-loop-boundary.zip) | Read PCM endpoint samples | — | [Cut footage to a beat](https://agensi.io/skills/cut-video-clips-to-music-beats-with-bpm-detection?utm_source=github&utm_medium=referral&utm_campaign=free_checks&utm_content=audio-loop-boundary) |
| [Audio Silence Map for WAV Files](checks/silence-time-map) | [ZIP](https://github.com/Aktenfein/neattasks-free-skills/releases/download/free-checks-v1.0.0/silence-time-map.zip) | Detect quiet passages with FFmpeg | FFmpeg and ffprobe 6+ | [Remove pauses](https://agensi.io/skills/remove-silent-pauses-from-talking-head-videos?utm_source=github&utm_medium=referral&utm_campaign=free_checks&utm_content=silence-time-map) |
| [Product Photo Coverage Checker by SKU and View](checks/sku-photo-coverage) | [ZIP](https://github.com/Aktenfein/neattasks-free-skills/releases/download/free-checks-v1.0.0/sku-photo-coverage.zip) | Preserve leading zeros | — | [Match images to SKUs](https://agensi.io/skills/product-photo-matcher?utm_source=github&utm_medium=referral&utm_campaign=free_checks&utm_content=sku-photo-coverage) |
| [UTM Link Audit from CSV](checks/utm-link-audit) | [ZIP](https://github.com/Aktenfein/neattasks-free-skills/releases/download/free-checks-v1.0.0/utm-link-audit.zip) | Check source, medium and campaign | — | [Build campaign links](https://agensi.io/skills/bulk-utm-campaign-link-builder-from-csv?utm_source=github&utm_medium=referral&utm_campaign=free_checks&utm_content=utm-link-audit) |
| [Screenshot Translation Coverage Checker](checks/screenshot-locale-check) | [ZIP](https://github.com/Aktenfein/neattasks-free-skills/releases/download/free-checks-v1.0.0/screenshot-locale-check.zip) | Detect blank translations | — | [Render localized screens](https://agensi.io/skills/localize-app-store-screenshots-from-a-translation-csv?utm_source=github&utm_medium=referral&utm_campaign=free_checks&utm_content=screenshot-locale-check) |
| [Exact Photo Duplicate Groups](checks/photo-byte-matches) | [ZIP](https://github.com/Aktenfein/neattasks-free-skills/releases/download/free-checks-v1.0.0/photo-byte-matches.zip) | Read files in small chunks | — | [Find similar photos](https://agensi.io/skills/find-duplicate-and-similar-product-photos?utm_source=github&utm_medium=referral&utm_campaign=free_checks&utm_content=photo-byte-matches) |
| [Podcast LUFS and True Peak Checker](checks/podcast-lufs-check) | [ZIP](https://github.com/Aktenfein/neattasks-free-skills/releases/download/free-checks-v1.0.0/podcast-lufs-check.zip) | Read LUFS and dBTP | FFmpeg 6+ | [Level podcast audio](https://agensi.io/skills/podcast-loudness-leveler-with-lufs-and-true-peak-report?utm_source=github&utm_medium=referral&utm_campaign=free_checks&utm_content=podcast-lufs-check) |
| [Search Console Brand and Nonbrand Query Split](checks/search-brand-split) | [ZIP](https://github.com/Aktenfein/neattasks-free-skills/releases/download/free-checks-v1.0.0/search-brand-split.zip) | Use a custom brand list | — | [Prioritize SEO opportunities](https://agensi.io/skills/google-search-console-seo-opportunities-from-csv-exports?utm_source=github&utm_medium=referral&utm_campaign=free_checks&utm_content=search-brand-split) |

Extract one ZIP, open its folder and try the sample. Choose a new folder for each run. Each check produces an HTML report, CSV and JSON. Supply only trusted local files. The scripts do not upload them.

```sh
python examples/make_sample.py sample
python scripts/check.py sample review
```

## Try a sample in under a minute

Download [Subtitle Error Scanner](https://github.com/Aktenfein/neattasks-free-skills/releases/download/subtitle-error-scanner-v1.0.0/subtitle-error-scanner.zip) and extract it. Open a terminal in the folder containing `subtitle-error-scanner/` and run the following command with Python 3.10 or later. On Windows, `py -3` also works.

```sh
python subtitle-error-scanner/scripts/run.py subtitle-error-scanner/examples/job.json my-first-check
```

Open `my-first-check/flags.csv`. The second subtitle starts at 2.1 s while the first one ends at 2.2 s. The scanner finds that overlap and flags the short reading time. Change the start to 2.2 s and the end to 4 s in a copy of the sample. Move the third cue later, then rerun with a fresh destination to check the difference.

Two more examples that work with the included data:

```sh
python shopify-csv-health-check/scripts/run.py shopify-csv-health-check/examples/job.json stock-review
python video-timestamp-planner/scripts/run.py video-timestamp-planner/examples/job.json clip-review
```

Look for the two North entries for SKU 0017 and for three clip ranges totalling 7.9 seconds. For the media checks, supply your own local video or image files. Every folder includes a worked example in its examples folder.

## Use your own files

Copy the relevant example job, replace its paths and choose a new output directory. Relative file paths resolve from the job file. For agent use, point your local coding agent at the selected folder and ask it to follow the instructions in SKILL.md. Example request:

> Check stock.csv using SKU, Location and On hand (new). Report repeated pairs and blank quantities. Keep the original file intact.

The scripts make no network requests and require no API keys. Your agent may have its own data handling settings. Keep sensitive input files outside public repositories. Review findings before any edits or imports. All nineteen tools are free to run on your own files. Please use synthetic examples when reporting issues.

## Optional paid tools

The five original checks also work independently. If you want to act on a result, these NeatTasks downloads are available separately. Gumroad handles checkout and delivers the files.

| After you run… | What you can do next | Paid download |
| --- | --- | --- |
| Subtitle Error Scanner | Trim short overlaps and flag captions that need manual edits. | [Caption Repair Kit](https://neattasks.gumroad.com/l/caption-repair-kit?utm_source=github&utm_medium=referral&utm_campaign=neattasks_free_skills&utm_content=caption-repair-kit) |
| Video Timestamp Planner | Export named MP4 clips from a CSV cut list. | [Timecode Batch Export](https://neattasks.gumroad.com/l/timecode-batch-export?utm_source=github&utm_medium=referral&utm_campaign=neattasks_free_skills&utm_content=timecode-batch-export) |
| Shopify CSV Health Check | Compare warehouse counts by SKU and location, then export only the changes you approve. | [Shopify Stock Review](https://neattasks.gumroad.com/l/shopify-stock-review?utm_source=github&utm_medium=referral&utm_campaign=neattasks_free_skills&utm_content=shopify-stock-review) |

Built by **NeatTasks**. For additional editing and shop tools, visit [our catalog](https://neattasks.gumroad.com?utm_source=github&utm_medium=referral&utm_campaign=neattasks).