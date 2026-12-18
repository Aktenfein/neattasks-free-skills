# NeatTasks · Free local skills

Check captions, inventory exports and media before handing them off. These five tools run locally with a short Python command. Each folder includes a `SKILL.md` for Codex or a compatible agent, a readable script and an editable example job.

## Try a sample in under a minute

Download [the five skill folders, examples and guides](neattasks-free-skills.zip) and extract them. The five individual Python files here are identical copies of the scripts for easy code review. In a terminal inside the extracted folder, run the following command with Python 3.10 or later. On Windows, `py -3` also works.

```sh
python subtitle-error-scanner/scripts/run.py subtitle-error-scanner/examples/job.json my-first-check
```

Open `my-first-check/flags.csv`. The second subtitle starts at 2.1 s while the first one ends at 2.2 s. The scanner finds that overlap and flags the short reading time. Change the start to 2.2 s and the end to 4 s in a copy of the sample. Move the third cue later, then rerun with a fresh destination to check the difference.

## Pick a task

| Skill | Input | Result | Requirements beyond Python |
| --- | --- | --- | --- |
| [Subtitle Error Scanner](subtitle-error-scanner.py) | UTF-8 SRT | Cue numbers, overlaps and readability flags | None |
| [Shopify CSV Health Check](shopify-csv-health-check.py) | Stock counts by SKU and location | Source records for duplicate keys and suspect counts | None |
| [Video Timestamp Planner](video-timestamp-planner.py) | Named clip ranges and duration | A cut list and overlap review | None |
| [Video Resolution Checker](video-resolution-checker.py) | 1–300 video files | Dimensions, orientation, aspect ratio, codec and FPS | ffprobe |
| [Product Image Size Analyzer](product-image-size-analyzer.py) | 1–500 photos | A CSV sorted by bytes with size warnings | Pillow 10.1+ |

Two more examples that work with the included data:

```sh
python shopify-csv-health-check/scripts/run.py shopify-csv-health-check/examples/job.json stock-review
python video-timestamp-planner/scripts/run.py video-timestamp-planner/examples/job.json clip-review
```

Look for the two North entries for SKU 0017 and for three clip ranges totalling 7.9 seconds. For the media checks, supply your own local video or image files. Every folder includes a worked example in its examples folder.

## Use your own files

Copy the relevant example job, replace its paths and choose a new output directory. Relative file paths resolve from the job file. For agent use, point your local coding agent at the selected folder and ask it to follow the instructions in SKILL.md. Example request:

> Check stock.csv using SKU, Location and On hand (new). Report repeated pairs and blank quantities. Keep the original file intact.

The scripts make no network requests and require no API keys. Your agent may have its own data handling settings. Keep sensitive input files outside public repositories. Review findings before any edits or imports. These five tools are free to run on your own files. Please use synthetic examples when reporting issues.

## Optional paid tools

The five checks above work on their own. If you want to act on a result, these NeatTasks downloads are available separately. Gumroad handles checkout and delivers the files.

| After you run… | What you can do next | Paid download |
| --- | --- | --- |
| Subtitle Error Scanner | Trim short overlaps and flag captions that need manual edits. | [Caption Repair Kit](https://neattasks.gumroad.com/l/caption-repair-kit?utm_source=github&utm_medium=referral&utm_campaign=neattasks_free_skills&utm_content=caption-repair-kit) |
| Video Timestamp Planner | Export named MP4 clips from a CSV cut list. | [Timecode Batch Export](https://neattasks.gumroad.com/l/timecode-batch-export?utm_source=github&utm_medium=referral&utm_campaign=neattasks_free_skills&utm_content=timecode-batch-export) |
| Shopify CSV Health Check | Compare warehouse counts by SKU and location, then export only the changes you approve. | [Shopify Stock Review](https://neattasks.gumroad.com/l/shopify-stock-review?utm_source=github&utm_medium=referral&utm_campaign=neattasks_free_skills&utm_content=shopify-stock-review) |

Built by **NeatTasks**. For additional editing and shop tools, visit [our catalog](https://neattasks.gumroad.com?utm_source=github&utm_medium=referral&utm_campaign=neattasks).