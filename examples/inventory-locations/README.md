# Is a repeated SKU a duplicate?

Open [counts.csv](counts.csv) as plain text to keep leading zeros. There are five stock counts, four distinct SKU and location pairs, and two findings.

| CSV rows | SKU | Location | What needs attention? |
| --- | --- | --- | --- |
| 2 and 4 | 0017 | North | The counts conflict. Verify whether 12 or 10 is correct before any import. |
| 3 | 0017 | South | This is a separate location. Keep the 8 units separate. |
| 5 | 0020 | South | An explicit zero is a valid integer. Verify that zero was intended. |
| 6 | 0021 | Central, East | The quantity is blank. Ask for the count before filling it in. |

## Run the check

Download or clone this repository. Using Python 3.10 or later, from `examples/inventory-locations` run

```sh
python ../../shopify-csv-health-check.py job.json review
```

Open `review/inventory-flags.csv` and compare it with the [reference report](expected/inventory-flags.csv). Use a new destination folder on each run. As an experiment, make a copy with row 4 removed. Point a copy of the job at your edited CSV and run the check again. The missing quantity should be the only finding left.

## Try it with Codex

> Check counts.csv using ../../shopify-csv-health-check.py and job.json. Keep leading zeros. Group by SKU and location. Explain which two rows conflict and why the quantity on row 6 needs review. Keep all original files intact.

This is a structural check of three fields. It does not connect to Shopify or approve an import. Real stock decisions require a verified count.
