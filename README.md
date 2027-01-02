# NeatTasks · Free local skills for Codex and Python

Check SRT subtitles, Shopify inventory CSVs, product photos and video files before handing them off. The 20 checks run locally with a short Python command. Each of those 20 ZIPs includes a `SKILL.md` for Codex or a compatible agent, a readable script and a sample job or local sample generator.

[Video, audio, image and analytics checks](#ten-more-free-checks) · [All releases](https://github.com/Aktenfein/neattasks-free-skills/releases)

[18 updated offline tools](#offline-workspaces)

## Offline workspaces

Download one ZIP below and extract it. Open WORKSPACE.html in desktop Chrome or Edge. Each page works locally. Plan editors prepare JSON for the included Python commands. They do not run the media export. The earlier releases and command-line examples remain available below.

| Current ZIP | Version | In the browser |
| --- | --- | --- |
| [Loop Boundary Check](downloads/audio-loop-boundary.zip) | 1.1.0 | Listen across the join and compare the last and first samples of each channel. |
| [Chapter Check](downloads/chapter-list-check.zip) | 1.2.0 | Check chapter spacing through the last second and export a WebVTT track. |
| [GoPro Chapters](downloads/gopro-chapter-check.zip) | 1.1.0 | Check each card separately so another card cannot hide a missing chapter. |
| [Listing Cover Lite](downloads/listing-gallery-lite.zip) | 1.2.0 | Compare a cover and its source. Inspect the edges and test a 4∶3 crop. |
| [Transcript Inventory](downloads/podcast-transcript-inventory.zip) | 1.1.0 | Identify duplicate episode IDs and compare language coverage without fetching links. |
| [Photo Size Check](downloads/product-image-size-analyzer.zip) | 1.2.0 | Preview a centered store tile. Check crop loss and enlargement with and without EXIF rotation in cover.csv. |
| [Product Page Lite](downloads/product-page-lite.zip) | 1.2.0 | Decode a photo and save an offline product page with your own title and description. |
| [Sale Time Preview](downloads/sale-time-preview.zip) | 1.1.0 | Spot missing or repeated local times before scheduling a sale. |
| [Stock CSV Check](downloads/shopify-csv-health-check.zip) | 1.1.0 | Match SKU, stock and location fields against the selected CSV headers. |
| [Silence Timeline](downloads/silence-time-map.zip) | 1.2.0 | Find shared pauses across channels and listen to a selected boundary. |
| [Size Chart Coverage](downloads/size-chart-coverage.zip) | 1.1.0 | Compare products and sizes across two files. Keep repeated sizes separate. |
| [Subtitle End Check](downloads/subtitle-end-check.zip) | 1.1.0 | See each cue that runs beyond the cut and measure its overhang. |
| [Subtitle Scanner](downloads/subtitle-error-scanner.zip) | 1.2.0 | Set reading speed and line length limits for a caption review. |
| [Subtitle Term Finder](downloads/subtitle-term-finder.zip) | 1.1.0 | Find a whole word or phrase across cues and save matching timecodes. |
| [MP4 Size Lite](downloads/video-compressor-lite.zip) | 1.2.0 | Compare the source and compressed clip at a shared time and check the size cap. |
| [Video Trim Lite](downloads/video-creator-lite.zip) | 1.2.0 | Line up the original and the trimmed MP4 using the cut offset. |
| [Video Size Check](downloads/video-resolution-checker.zip) | 1.2.0 | Preview clips offline. Compare player and stored dimensions and flag rotation-dependent layouts in orientation.csv with ffprobe. |
| [Video Cut Planner](downloads/video-timestamp-planner.zip) | 1.2.0 | Merge overlapping selections, check unique runtime and keep each marker with its local times in the new cut. |

## Try one real job before you choose a tool

Open the free browser examples directly. [Should two speakers overlap?](https://neattasks.pages.dev/srt-checker?utm_source=github&utm_medium=referral&utm_campaign=field_test&utm_content=voices#overlap-example) · [Which products are missing photos?](https://neattasks.pages.dev/product-image-maker?utm_source=github&utm_medium=referral&utm_campaign=field_test&utm_content=missing_photo#batch-example)

**[Fix a six-second subtitle file](field-test/README.md#edit-subtitles)** · Compare the original with a corrected SRT. Find the line that still needs a human edit.

**[Export two product galleries](field-test/README.md#prepare-a-product-gallery)** · Inspect all 12 results and find the missing photo in a three-row catalog.

We’re looking for two or three editors or shop owners to [try the examples and tell us what got in the way](https://github.com/Aktenfein/neattasks-free-skills/issues). The samples are free. The two optional full workflows are paid NeatTasks products.

## Five new checks for video, podcasts and shops

Choose one ZIP and unpack it in its own folder. Open `SKILL.md` or run the included example with Python 3.10 or later. Each check prints JSON and works without an account. Optional full workflows are paid products by NeatTasks.

| Free skill and source | ZIP | Example result | Optional paid workflow |
| --- | --- | --- | --- |
| [Subtitle End Check](checks/subtitle-end-check/SKILL.md) | [ZIP](https://github.com/Aktenfein/neattasks-free-skills/releases/download/delivery-checks-v1.0.0/subtitle-end-check.zip) | Cue 2 ends at 184.200 s in a 182 s video. It runs 2.200 s past the cut. | [Course Delivery Kit](https://agensi.io/skills/course-video-packager-for-lessons-captions-and-worksheets?utm_source=github&utm_medium=referral&utm_campaign=free_checks_21&utm_content=subtitle-end-check) |
| [GoPro Chapter Check](checks/gopro-chapter-check/SKILL.md) | [ZIP](https://github.com/Aktenfein/neattasks-free-skills/releases/download/delivery-checks-v1.0.0/gopro-chapter-check.zip) | GX010042.MP4, GX020042.MP4 and GX040042.MP4 point to one gap. Look for GX030042.MP4. | [Camera Chapter Map](https://agensi.io/skills/gopro-chapter-gaps-and-multi-camera-coverage-timeline?utm_source=github&utm_medium=referral&utm_campaign=free_checks_21&utm_content=gopro-chapter-check) |
| [Podcast Transcript Inventory](checks/podcast-transcript-inventory/SKILL.md) | [ZIP](https://github.com/Aktenfein/neattasks-free-skills/releases/download/delivery-checks-v1.0.0/podcast-transcript-inventory.zip) | Three episodes checked for German. One has a German transcript, one has no link and one only lists English. | [Podcast Feed Handover](https://agensi.io/skills/podcast-rss-migration-check-for-transcripts-and-chapters?utm_source=github&utm_medium=referral&utm_campaign=free_checks_21&utm_content=podcast-transcript-inventory) |
| [Sale Time Preview](checks/sale-time-preview/SKILL.md) | [ZIP](https://github.com/Aktenfein/neattasks-free-skills/releases/download/delivery-checks-v1.0.0/sale-time-preview.zip) | A 22:00 to 03:30 sale at +02:00 starts at 20:00 UTC, or 16:00 at −04:00. It runs 5 h 30 min. | [Sale Window Check](https://agensi.io/skills/merchant-feed-sale-price-schedule-and-time-zone-check?utm_source=github&utm_medium=referral&utm_campaign=free_checks_21&utm_content=sale-time-preview) |
| [Size Chart Coverage](checks/size-chart-coverage/SKILL.md) | [ZIP](https://github.com/Aktenfein/neattasks-free-skills/releases/download/delivery-checks-v1.0.0/size-chart-coverage.zip) | TEE-01 offers S, M, L and XL. Its supplier chart covers three of four sizes. L is missing. | [Size Chart Mapper](https://agensi.io/skills/supplier-size-charts-to-product-html-with-unit-checks?utm_source=github&utm_medium=referral&utm_campaign=free_checks_21&utm_content=size-chart-coverage) |

## Make a first export with a free Lite skill

Open a skill name below for the input, the actual result, a command you can copy and a check to run before sharing.

These four additional tools work locally. Use a copy of your own media. No sign-in, external API key or watermark is required by these scripts.

[Try the interactive examples](https://neattasks.pages.dev/skill-demos) to compare a first export with the full workflows.

| Skill and example | Download | Result | Requirements | Optional paid workflow |
| --- | --- | --- | --- | --- |
| [Product Page Lite · Offline HTML preview](lite/product-page-lite/README.md) | [ZIP](https://github.com/Aktenfein/neattasks-free-skills/releases/download/free-lite-v1.0.0/product-page-lite.zip) | Turn a local photo and copy into a standalone HTML preview. | Python 3.10+ | [Variants and stock states](https://agensi.io/skills/product-page-studio-build-a-responsive-store-landing-page?utm_source=github&utm_medium=referral&utm_campaign=lite&utm_content=product-page) |
| [Video Creator Lite · Trim MP4 by time](lite/video-creator-lite/README.md) | [ZIP](https://github.com/Aktenfein/neattasks-free-skills/releases/download/video-creator-lite-v1.1.0/video-creator-lite-1.1.0.zip) | Cut one SDR clip by time and choose which audio track to keep. | Python 3.10+, FFmpeg 6+ | [Music, captions and four formats](https://agensi.io/skills/video-creator-studio-cut-clips-to-music-with-captions?utm_source=github&utm_medium=referral&utm_campaign=lite&utm_content=video-creator) |
| [Listing Gallery Lite · 4:3 product cover](lite/listing-gallery-lite/README.md) | [ZIP](https://github.com/Aktenfein/neattasks-free-skills/releases/download/free-checks-2026-12-25/listing-gallery-lite-1.1.0.zip) | Make a titled 1600 × 1200 PNG. Optionally center the product inside uneven transparent margins. | Python 3.10+, Pillow 10.1+ | [Six images and a review page](https://agensi.io/skills/product-listing-images-from-screenshots-and-photos?utm_source=github&utm_medium=referral&utm_campaign=lite&utm_content=listing-gallery) |
| [Video Compressor Lite · MP4 size limit](lite/video-compressor-lite/README.md) | [ZIP](https://github.com/Aktenfein/neattasks-free-skills/releases/download/free-updates-v1.1.0/video-compressor-lite-1.1.0.zip) | Pick the audio track and check the MP4 against an upload limit. | Python 3.10+, FFmpeg 6+ | [Batch exports, size retries and comparison reports](https://agensi.io/skills/compress-video-to-a-target-file-size-in-mb?utm_source=github&utm_medium=referral&utm_campaign=lite&utm_content=video-compressor) |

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
| [Subtitle Error Scanner · SRT validator](subtitle-error-scanner.py) | [**ZIP**](https://github.com/Aktenfein/neattasks-free-skills/releases/download/free-updates-v1.1.0/subtitle-error-scanner-1.1.0.zip "Download Subtitle Error Scanner") | UTF-8 SRT | Overlapping pairs in milliseconds, cue order and readability | None |
| [Shopify CSV Health Check · Inventory by SKU](shopify-csv-health-check.py) | [**ZIP**](https://github.com/Aktenfein/neattasks-free-skills/releases/download/shopify-csv-health-check-v1.0.0/shopify-csv-health-check.zip "Download Shopify CSV Health Check") | Stock counts by SKU and location | Source records for duplicate keys and suspect counts | None |
| [Video Timestamp Planner · CSV cut list](video-timestamp-planner.py) | [**ZIP**](https://github.com/Aktenfein/neattasks-free-skills/releases/download/video-timestamp-planner-v1.0.0/video-timestamp-planner.zip "Download Video Timestamp Planner") | Named clip ranges and duration | A cut list and overlap review | None |
| [Video Resolution Checker · FPS and aspect ratio](video-resolution-checker.py) | [**ZIP**](https://github.com/Aktenfein/neattasks-free-skills/releases/download/video-resolution-checker-v1.0.0/video-resolution-checker.zip "Download Video Resolution Checker") | 1–300 video files | Dimensions, orientation, aspect ratio, codec and FPS | ffprobe |
| [Product Image Size Analyzer · CSV file size report](product-image-size-analyzer.py) | [**ZIP**](https://github.com/Aktenfein/neattasks-free-skills/releases/download/product-image-size-analyzer-v1.0.0/product-image-size-analyzer.zip "Download Product Image Size Analyzer") | 1–500 photos | A CSV sorted by bytes with size warnings | Pillow 10.1+ |

You can also download [the five original skills together](neattasks-free-skills.zip) or browse the [individual releases](https://github.com/Aktenfein/neattasks-free-skills/releases) for setup notes and examples.

## Ten more free checks

Use these independently. The final column links to optional paid NeatTasks products on Agensi. No account or purchase is required to run the checks.

| Source and instructions | Download | What it checks | Beyond Python | Optional paid workflow |
| --- | --- | --- | --- | --- |
| [YouTube Chapter Timestamp Checker](checks/chapter-list-check) | [ZIP](https://github.com/Aktenfein/neattasks-free-skills/releases/download/free-checks-2026-12-25/chapter-list-check-1.1.0.zip) | Check chapter spacing and the last chapter with an optional duration | — | [Create chapter exports](https://agensi.io/skills/youtube-chapters-from-csv-with-webvtt-and-ffmetadata?utm_source=github&utm_medium=referral&utm_campaign=free_checks&utm_content=chapter-list-check) |
| [Subtitle Glossary and Brand Name Finder for SRT](checks/subtitle-term-finder) | [ZIP](https://github.com/Aktenfein/neattasks-free-skills/releases/download/free-checks-v1.0.0/subtitle-term-finder.zip) | Match glossary entries to SRT cues | — | [Repair subtitle overlaps](https://agensi.io/skills/fix-overlapping-subtitles-in-srt-and-webvtt-files?utm_source=github&utm_medium=referral&utm_campaign=free_checks&utm_content=subtitle-term-finder) |
| [WAV Loop Boundary Checker · Check loop points](checks/audio-loop-boundary) | [ZIP](https://github.com/Aktenfein/neattasks-free-skills/releases/download/free-checks-v1.0.0/audio-loop-boundary.zip) | Read PCM endpoint samples | — | [Cut footage to a beat](https://agensi.io/skills/cut-video-clips-to-music-beats-with-bpm-detection?utm_source=github&utm_medium=referral&utm_campaign=free_checks&utm_content=audio-loop-boundary) |
| [Audio Silence Map for WAV Files](checks/silence-time-map) | [ZIP](https://github.com/Aktenfein/neattasks-free-skills/releases/download/free-checks-2026-12-25/silence-time-map-1.1.0.zip) | Find silence on the left, right or both channels and export Audacity labels | FFmpeg and ffprobe 6+ | [Remove pauses](https://agensi.io/skills/remove-silent-pauses-from-talking-head-videos?utm_source=github&utm_medium=referral&utm_campaign=free_checks&utm_content=silence-time-map) |
| [Product Photo Coverage Checker by SKU and View](checks/sku-photo-coverage) | [ZIP](https://github.com/Aktenfein/neattasks-free-skills/releases/download/free-checks-v1.0.0/sku-photo-coverage.zip) | Preserve leading zeros | — | [Match images to SKUs](https://agensi.io/skills/product-photo-matcher?utm_source=github&utm_medium=referral&utm_campaign=free_checks&utm_content=sku-photo-coverage) |
| [UTM Link Audit from CSV](checks/utm-link-audit) | [ZIP](https://github.com/Aktenfein/neattasks-free-skills/releases/download/free-checks-v1.0.0/utm-link-audit.zip) | Check source, medium and campaign | — | [Build campaign links](https://agensi.io/skills/bulk-utm-campaign-link-builder-from-csv?utm_source=github&utm_medium=referral&utm_campaign=free_checks&utm_content=utm-link-audit) |
| [Screenshot Translation Coverage Checker](checks/screenshot-locale-check) | [ZIP](https://github.com/Aktenfein/neattasks-free-skills/releases/download/free-checks-v1.0.0/screenshot-locale-check.zip) | Detect blank translations | — | [Render localized screens](https://agensi.io/skills/localize-app-store-screenshots-from-a-translation-csv?utm_source=github&utm_medium=referral&utm_campaign=free_checks&utm_content=screenshot-locale-check) |
| [Exact Photo Duplicate Groups · Find identical files](checks/photo-byte-matches) | [ZIP](https://github.com/Aktenfein/neattasks-free-skills/releases/download/free-checks-v1.0.0/photo-byte-matches.zip) | Read files in small chunks | — | [Find similar photos](https://agensi.io/skills/find-duplicate-and-similar-product-photos?utm_source=github&utm_medium=referral&utm_campaign=free_checks&utm_content=photo-byte-matches) |
| [Podcast LUFS and True Peak Checker](checks/podcast-lufs-check) | [ZIP](https://github.com/Aktenfein/neattasks-free-skills/releases/download/free-checks-v1.0.0/podcast-lufs-check.zip) | Read LUFS and dBTP | FFmpeg 6+ | [Level podcast audio](https://agensi.io/skills/podcast-loudness-leveler-with-lufs-and-true-peak-report?utm_source=github&utm_medium=referral&utm_campaign=free_checks&utm_content=podcast-lufs-check) |
| [Search Console Brand and Nonbrand Query Split](checks/search-brand-split) | [ZIP](https://github.com/Aktenfein/neattasks-free-skills/releases/download/free-checks-v1.0.0/search-brand-split.zip) | Use a custom brand list | — | [Prioritize SEO opportunities](https://agensi.io/skills/google-search-console-seo-opportunities-from-csv-exports?utm_source=github&utm_medium=referral&utm_campaign=free_checks&utm_content=search-brand-split) |

Extract one ZIP, open its folder and try the sample. Choose a new folder for each run. Each check produces an HTML report, CSV and JSON. Supply only trusted local files. The scripts do not upload them.

```sh
python examples/make_sample.py sample
python scripts/check.py sample review
```

## Try a sample in under a minute

Download [Subtitle Error Scanner](https://github.com/Aktenfein/neattasks-free-skills/releases/download/free-updates-v1.1.0/subtitle-error-scanner-1.1.0.zip) and extract it. Open a terminal in the folder containing `subtitle-error-scanner/` and run the following command with Python 3.10 or later. On Windows, `py -3` also works.

```sh
python subtitle-error-scanner/scripts/run.py subtitle-error-scanner/examples/job.json my-first-check
```

Open `my-first-check/flags.csv`. The second subtitle starts at 2.1 s while the first one ends at 2.2 s. The scanner finds that overlap and flags the short reading time. Change the start to 2.2 s and the end to 4 s in a copy of the sample. Move the third cue later, then rerun with a fresh destination to check the difference.

Version 1.1.0 also writes `overlaps.csv`. The two lines above overlap by 100 ms. To see why checking just the next line can miss a collision, run the second example.

```sh
python subtitle-error-scanner/scripts/run.py subtitle-error-scanner/examples/timing.json timing-review
```

Look for three pairs in `overlaps.csv` and one out-of-order block in `result.json`. Two cues that meet at the same instant are safe. Check simultaneous speakers before changing any timestamps.

Two more examples that work with the included data:

```sh
python shopify-csv-health-check/scripts/run.py shopify-csv-health-check/examples/job.json stock-review
python video-timestamp-planner/scripts/run.py video-timestamp-planner/examples/job.json clip-review
```

Look for the two North entries for SKU 0017 and for three clip ranges totalling 7.9 seconds. For the media checks, supply your own local video or image files. Every folder includes a worked example in its examples folder.

## Use your own files

Copy the relevant example job, replace its paths and choose a new output directory. Relative file paths resolve from the job file. For agent use, point your local coding agent at the selected folder and ask it to follow the instructions in SKILL.md. Example request:

> Check stock.csv using SKU, Location and On hand (new). Report repeated pairs and blank quantities. Keep the original file intact.

The scripts make no network requests and require no API keys. Your agent may have its own data handling settings. Keep sensitive input files outside public repositories. Review findings before any edits or imports. All 24 tools are free to run on your own files. Please use synthetic examples when reporting issues.

## Optional paid tools

The five original checks also work independently. If you want to act on a result, these NeatTasks downloads are available separately. Gumroad handles checkout and delivers the files.

| After you run… | What you can do next | Paid download |
| --- | --- | --- |
| Subtitle Error Scanner | Trim short overlaps and flag captions that need manual edits. | [Caption Repair Kit](https://neattasks.gumroad.com/l/caption-repair-kit?utm_source=github&utm_medium=referral&utm_campaign=neattasks_free_skills&utm_content=caption-repair-kit) |
| Video Timestamp Planner | Export named MP4 clips from a CSV cut list. | [Timecode Batch Export](https://neattasks.gumroad.com/l/timecode-batch-export?utm_source=github&utm_medium=referral&utm_campaign=neattasks_free_skills&utm_content=timecode-batch-export) |
| Shopify CSV Health Check | Compare warehouse counts by SKU and location, then export only the changes you approve. | [Shopify Stock Review](https://neattasks.gumroad.com/l/shopify-stock-review?utm_source=github&utm_medium=referral&utm_campaign=neattasks_free_skills&utm_content=shopify-stock-review) |

### More local workflows for editors and online shops

These are separate, paid downloads from NeatTasks. Each includes a sample job you can run before using your own files. All 24 free tools above work independently.

| Paid skill | What it does | Store |
| --- | --- | --- |
| Shopify bundle pick lists | Count bundle components once and flag incomplete orders. | [Agensi](https://agensi.io/skills/shopify-bundle-pick-lists-from-orders-and-custom-sets?utm_source=github&utm_medium=referral&utm_campaign=neattasks_free_skills&utm_content=bundle-pick) · [Gumroad](https://neattasks.gumroad.com/l/qboqbx?utm_source=github&utm_medium=referral&utm_campaign=neattasks_free_skills&utm_content=bundle-pick) |
| Proxy relink map for camera footage | Compare existing originals and proxies with duplicate camera filenames. | [Agensi](https://agensi.io/skills/video-proxy-relink-map-for-duplicate-camera-filenames?utm_source=github&utm_medium=referral&utm_campaign=neattasks_free_skills&utm_content=proxy-relink) · [Gumroad](https://neattasks.gumroad.com/l/zuvlh?utm_source=github&utm_medium=referral&utm_campaign=neattasks_free_skills&utm_content=proxy-relink) |
| Shopify variant recovery | Compare two exports to recover previous sizes and image references. | [Agensi](https://agensi.io/skills/shopify-variant-recovery-report-for-missing-sizes-and-images?utm_source=github&utm_medium=referral&utm_campaign=neattasks_free_skills&utm_content=variant-recovery) · [Gumroad](https://neattasks.gumroad.com/l/chndme?utm_source=github&utm_medium=referral&utm_campaign=neattasks_free_skills&utm_content=variant-recovery) |
| Watermark MP4 review copies | Make one review copy per recipient code and check the placement. | [Agensi](https://agensi.io/skills/batch-watermark-video-review-copies-by-recipient-code?utm_source=github&utm_medium=referral&utm_campaign=neattasks_free_skills&utm_content=review-copies) · [Gumroad](https://neattasks.gumroad.com/l/lwdevo?utm_source=github&utm_medium=referral&utm_campaign=neattasks_free_skills&utm_content=review-copies) |
| Personalized print proofs | Preview names and flag text overflow before printing. | [Agensi](https://agensi.io/skills/personalized-order-proofs-with-text-overflow-checks?utm_source=github&utm_medium=referral&utm_campaign=neattasks_free_skills&utm_content=order-proofs) · [Gumroad](https://neattasks.gumroad.com/l/zvctr?utm_source=github&utm_medium=referral&utm_campaign=neattasks_free_skills&utm_content=order-proofs) |
| Video revision notes | Map timecoded feedback between cuts and frame rates. | [Agensi](https://agensi.io/skills/merge-video-review-notes-across-cuts-and-frame-rates?utm_source=github&utm_medium=referral&utm_campaign=neattasks_free_skills&utm_content=edit-notes) · [Gumroad](https://neattasks.gumroad.com/l/txwtbe?utm_source=github&utm_medium=referral&utm_campaign=neattasks_free_skills&utm_content=edit-notes) |
| Wall art print sets | Keep a consistent crop across a series and protect signatures. | [Agensi](https://agensi.io/skills/batch-print-ratios-for-coordinated-wall-art-sets?utm_source=github&utm_medium=referral&utm_campaign=neattasks_free_skills&utm_content=print-series) · [Gumroad](https://neattasks.gumroad.com/l/vhiohf?utm_source=github&utm_medium=referral&utm_campaign=neattasks_free_skills&utm_content=print-series) |
| Markdown screenshot audit | Find every document that uses a changed screenshot. | [Agensi](https://agensi.io/skills/refresh-shared-markdown-screenshots-across-languages?utm_source=github&utm_medium=referral&utm_campaign=neattasks_free_skills&utm_content=docs-refresh) · [Gumroad](https://neattasks.gumroad.com/l/kosytm?utm_source=github&utm_medium=referral&utm_campaign=neattasks_free_skills&utm_content=docs-refresh) |
| OBS multitrack audio export | Export WAV files, flag digital silence and detect duplicate tracks. | [Agensi](https://agensi.io/skills/obs-multitrack-wav-export-and-silent-track-check?utm_source=github&utm_medium=referral&utm_campaign=neattasks_free_skills&utm_content=obs-handoff) · [Gumroad](https://neattasks.gumroad.com/l/apuio?utm_source=github&utm_medium=referral&utm_campaign=neattasks_free_skills&utm_content=obs-handoff) |
| Wholesale order checks | Check prices, minimum quantities and case packs against a catalog. | [Agensi](https://agensi.io/skills/wholesale-order-review-for-prices-minimums-and-case-packs?utm_source=github&utm_medium=referral&utm_campaign=neattasks_free_skills&utm_content=wholesale-review) · [Gumroad](https://neattasks.gumroad.com/l/kvrryt?utm_source=github&utm_medium=referral&utm_campaign=neattasks_free_skills&utm_content=wholesale-review) |

Built by **NeatTasks**. For additional editing and shop tools, visit [our catalog](https://neattasks.gumroad.com?utm_source=github&utm_medium=referral&utm_campaign=neattasks).
