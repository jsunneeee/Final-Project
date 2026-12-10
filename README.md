# CSE 163 Final Project: Exploring AI Crawler Access Rules

Author: Jason Lee | CSE 163, Autumn 2026

This project compares crawler purposes in a documented 10-record reference and
reviews **14 manually selected, short robots.txt excerpts** to check whether
an explicit `Disallow: /` was observed for GPTBot versus Googlebot.

This is **not** a dataset of actual crawler visits, complete website policies,
or a random sample of domains. A missing observed root disallow does **not**
mean the site permits the crawler. Do not generalize the exploratory p-value
or use the excerpts as policy advice.

## Setup

1. Download or clone the project repository.
2. Open a terminal **in the project root** (the folder containing `eda.py`).
3. Install Python 3 and the libraries (pandas, Matplotlib, and seaborn used in class):

   ```bash
   python3 -m pip install -r requirements.txt
   ```

4. Confirm `data/crawlers.csv`, `data/robots_sources.csv`,
   `data/robots_excerpts/`, and `figures/` are present.

## Reproduce every result

Run these commands from the project root:

```bash
python3 data_processing.py
python3 eda.py
python3 analysis.py
python3 test_data_processing.py
python3 test_eda.py
python3 test_analysis.py
python3 -m flake8 data_processing.py eda.py analysis.py test_data_processing.py test_eda.py test_analysis.py
```

The programs use local checked-in inputs, so no internet connection or API key
is required. `eda.py` creates Figure 1 and Figure 2. `analysis.py` creates
Figure 3 (`figures/providers.png`) and Figure 4. Results and the two-sided
exact paired sign-test p-value are also printed in the terminal.

## Files

- `data_processing.py`: read the CSV, parse the plain-text policy excerpts,
  produce one record per website with the two root-disallow observations.
- `eda.py`: descriptive statistics and Figures 1 and 2.
- `analysis.py`: provider comparisons, paired counts, a simple exact test,
  Figures 3 and 4.
- `test_data_processing.py`: test mixed capitalization, comments, grouped
  agents, missing/partial rules, and the supplied files.
- `test_eda.py`: test categorical counts and missing values.
- `test_analysis.py`: test provider counts, paired comparisons and p-values.
- `data/crawlers.csv`: Alternate Futures crawler reference.
- `data/robots_sources.csv`: titles and URLs of 14 source excerpts.
- `data/robots_excerpts/*.txt`: *selected excerpts*, not whole robots.txt
  files. See `data/robots_excerpts/ABOUT.md` for caveats and provenance.
- `figures/`: output PNG plots. Figure 3 is `providers.png`.
- `part3_report.pdf`: report describing the results and limitations.

## Data sources and updates

Crawler reference: https://github.com/alternatefutures/ai-crawler-access-reference

Robots.txt source URLs and review date: `data/robots_sources.csv`.
These sites can change their policies. The checked-in excerpts are a snapshot
of selected text viewed through a web index on December 9, 2026, sometimes
from cached pages. This is an exploratory classroom illustration, not a
live downloader. Replace the excerpts with full verified site files for a
stronger study, and rerun the scripts before drawing policy conclusions.

## Limitations

The 14 sites were chosen for accessibility, **not randomly**. The parser
recognizes plain `User-agent`, `Allow`, and `Disallow` lines, simple grouped
agents, and `*` fallback. It checks for an exact root `Disallow: /` and does
not evaluate paths, URL precedence, special wildcard patterns, or crawler
compliance. The paired test only describes this selected sample; its p-value
is not evidence for a web-wide blocking difference. Historical trend data
are not available.

## Working with your existing project

These files are a **replacement draft**. Back up any newer edits in your
GitHub repository before adding them. Update your report and README after
making changes, so the code matches the report. The course asks for a
public repository link inside the submitted PDF; the final repository push
and visibility must be checked by the student.
