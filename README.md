# How financial brand preferences differ across generations

[Explore the dashboard](https://ziyiclaudiawang.github.io/financial-brand-explorer/) · [View brand action cards](https://intuify-brand-action-cards.brawny-scout-9754.chatgpt.site/) · [Browse the 117 priority comparisons](outputs/priority.csv)

Cash App usage was 40.5 percentage points higher among Gen Z than among Baby Boomers. Visa went the other way. What should a brand test when a large gap shows up?

| Current use | Gen Z | Baby Boomers | Difference (pp) |
|---|---:|---:|---:|
| Cash App | 54.9% | 14.4% | +40.5 |
| Visa | 36.7% | 57.6% | −20.9 |

The Intuify practicum team studied 982 survey respondents across 30 financial brands. We combined reported usage, preference, brand perceptions and open-ended responses. The study is cross-sectional and unweighted. The differences describe this sample.

## Reproduce the generation comparisons

Use Python 3.11 or newer from the repository root. No account or private survey file is needed for these commands.

```bash
python -m pip install -r requirements.txt
python analyze.py
python -m unittest -v
```

[Grouped counts](inputs/counts.csv) come from the Brand Metrics worksheet of the Team 2 landscape workbook. Each row represents one brand and age group. The script rebuilds all comparisons in memory and writes the priority subset to [priority.csv](outputs/priority.csv). Import `scan` from `analyze` for the full table. Differences are first group minus second group, computed before rounding.

| Screening step | Comparisons |
|---|---:|
| 30 brands × 8 measures × 6 generation pairs | 1,440 |
| Both denominators at least 30 | 1,396 |
| Holm-adjusted p below .05 | 120 |
| Also at least 10 percentage points apart in either direction | 117 across 23 brands |

We used two-sided Fisher exact tests for awareness, ever used, current use, Most Wanted, Least Wanted and preference salience among people aware of the brand. Salience counts either selection. Overall and aware-only net preference use Welch tests on scores of +1 for Most, −1 for Least and 0 otherwise. The code reconstructs sample variances from counts and reserves all 1,440 slots for Holm correction. The 10-point cutoff helps prioritize follow-up. It is a project choice.

## From evidence to a test

People who described a brand as innovative had 2.13 times the adjusted odds of naming it Most Wanted in the 30-brand model. Yet only 4 of 156 people explaining why they would consider Cash App mentioned innovation. Payments and transfers came up in 96 responses. These questions measure different things. A campaign experiment could compare a transfer demonstration with a general innovation claim and measure subsequent consideration.

## Research notebooks

The [notebooks](notebooks/) preserve Team 2’s analysis code with stored outputs and private file references removed. The commands above cover only the aggregate analysis. The original notebooks require authorized study inputs and their own Colab dependencies.

| Notebook | Inputs | Purpose |
|---|---|---|
| Data_Review_and_Preparation | Original survey, open ends and first-pass field map | Audit responses and prepare the shared sample |
| Brand_Landscape_Analysis | Prepared survey and open ends, variable dictionary, Phase 1 preparation workbook | Build brand metrics, tests and downstream features |
| Regression_Complete | Respondent_Brand_Data.csv | Model Most Wanted with respondent-clustered uncertainty |
| Regression_Extended_Five_Brand | Respondent_Brand_Data.csv | Fit separate models for five focus brands |
| Segmentation_Complete | Segmentation_Inputs.csv and Respondent_Brand_Data.csv | Compare needs profiles and check their stability |

The pooled context model uses 14,400 eligible evaluations from 977 people. The ratings model uses a smaller sample and excludes Chime and PayPal. Profile labels are exploratory. Neither model establishes causal effects.

## Project credits and privacy

Columbia University QMSS · Intuify practicum · Team 2. Claudia Wang led the brand landscape analysis and coordinated the [dashboard](https://github.com/ZiyiClaudiaWang/financial-brand-explorer). Regression, segmentation, open-ended coding and recommendations were collaborative team work.

This public version excludes survey microdata, transcripts, personal identifiers, internal documents and meeting materials. Keep private inputs and any notebook outputs out of Git. No redistribution license is granted here for client data or third-party materials.

## Reuse

The [MIT license](LICENSE) covers the standalone aggregate implementation and tests (`analyze.py` and `test_analysis.py`). Team notebooks and study data are outside that grant.
