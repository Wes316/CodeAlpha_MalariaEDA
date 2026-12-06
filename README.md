# CodeAlpha_MalariaEDA – Malaria in the WHO African Region, 2000–2024

**Exploratory Data Analysis (Task 2)** · Python · pandas · SciPy · statsmodels · Seaborn

> Done for the **CodeAlpha Data Analytics Internship**.
> Author: Friday Inalegwu · GitHub: [Wes316](https://github.com/Wes316)

## Objective
Ask meaningful questions *before* analysing, then explore the structure, trends, patterns and anomalies of WHO malaria data for the African Region, test a few hypotheses with statistics, and flag data-quality problems. I am a Biological Sciences graduate and research assistant in antimicrobial resistance and One Health, so disease burden and prevention coverage are a natural starting point.

## Dataset
## Data sources and licences
| Dataset | Source | Access date | Licence |
|---|---|---|---|
| WHO Global Health Observatory (GHO) malaria indicators | <https://ghoapi.azureedge.net/api/> (OData API; indicators `MALARIA_EST_CASES`, `MALARIA_EST_DEATHS`, `MALARIA_EST_INCIDENCE`, `MALARIA_EST_MORTALITY`, `MALARIA_ITN_USE`, `MALARIA_ITN_COVERAGE`, `MALARIA_IPTP3_COVERAGE`). Portal: <https://www.who.int/data/gho> | 6 December 2026 | CC BY-NC-SA 3.0 IGO (WHO) |

The raw long-format file is `data/who_gho_malaria_raw.csv` (1,123 country-year rows after pivoting; 13,215 raw rows covering all WHO regions). `fetch_data.py` re-downloads it. **No data were invented or altered**; values are exactly as returned by the WHO API. Scope: the **WHO African Region** (46 countries, 2000–2024). Note this is a WHO administrative grouping, not every country on the continent (e.g. Egypt, Sudan, Morocco and Somalia are in other WHO regions).

## Questions asked
1. Has the total burden of malaria (cases and deaths) actually fallen since 2000?
2. How concentrated is today's burden? How much sits in Nigeria and a few other countries?
3. Is Nigeria's per-person risk unusual, or is it big mainly because it is populous?
4. Is higher bed-net (ITN) use associated with lower incidence, across countries and within countries over time?
5. Did countries' incidence fall significantly between 2000 and 2024?
6. Which country-years look anomalous, and what data issues should readers know about?

## Method
* Load → inspect structure, dtypes, coverage → pivot to a country-year table.
* Data-quality audit: missingness, duplicates, zero/near-zero incidence countries, internal-consistency check, uncertainty-interval widths.
* Descriptive analysis and trend plots; concentration (share) analysis; robust outlier screening (median/MAD).
* Hypothesis tests: Spearman correlation (pooled and cross-section), country fixed-effects OLS with clustered standard errors, Wilcoxon signed-rank test (paired, 2000 vs 2024).
* Everything is in one commented notebook, `malaria_eda.ipynb` (executed, outputs saved).

## Key findings (numbers from the run)
1. **Cases rose, deaths fell.** Estimated cases went from 203,362,279 (2000) to 264,778,659 (2024), **+30.2%**, while deaths went from 803,875 to 578,766 (**-28.0%**). Deaths bottomed out at 544,801 in 2019 and are +6.2% since.
2. **A few countries carry the burden.** In 2024, Nigeria accounts for **25.9%** of regional cases (68.5 million) and **32.0%** of deaths (184,933). The top four (Nigeria, DR Congo, Uganda, Ethiopia) hold 48.8% of cases and 50.3% of deaths; 5 countries make up half of all cases.
3. **Nigeria is big *and* high-risk.** Death rate 79.5 per 100,000 vs a median of 40.2 across 39 endemic countries (rank 3); incidence 294 vs median 249 per 1,000 (rank 10); 2.70 deaths per 1,000 cases vs median 1.94. No country is a statistical outlier (robust z > 3.5), so "high", not "anomalous".
4. **Bed nets: the answer depends on the lens (Simpson-style trap).** Pooled over country-years, ITN use and incidence are negatively correlated (Spearman ρ = -0.24, n = 925, p = 4.5e-14). In the 2024 cross-section the sign flips (ρ = +0.31, n = 37, p = 0.063, not significant at 5%), plausibly because nets are targeted at high-transmission places. A within-country fixed-effects model (with a time trend) gives **-10.4 cases per 1,000 for every +10 points of ITN use** (95% CI -14.0 to -6.7, p < 0.001). Observational only – no causal claim.
5. **Most countries made progress, two did not.** Incidence fell in **37 of 39** endemic countries between 2000 and 2024 (median change -34.0%, Wilcoxon p = 4.1e-08). Biggest falls: Zimbabwe (-88.9%), Namibia (-86.6%), São Tomé and Príncipe (-86.4%). Rises: Eritrea (+439.1%, from 19.0 to 102.4 per 1,000) and Madagascar (+365.7%, 54.9 to 255.4). Nigeria fell about 27% (402 to 294 per 1,000).
6. **Data issues and anomalies.** (a) Burden indicators are *modelled* estimates with wide uncertainty – the median relative width of the cases interval is 0.63; Nigeria's 2024 cases range from 49.1 million to 92.5 million. (b) Prevention indicators are sparse: 17.6% of ITN-use, 67.1% of ITN-access and 70.6% of IPTp3 values are missing; nine countries have no ITN data at all. (c) Six countries have <1 case per 1,000 (Algeria and Mayotte exactly 0) and were excluded from burden rankings; Mauritius has a single year; Cabo Verde 2000 has no mortality value. (d) 51 of 914 country-years show jumps of ≥50% that are also robust-z outliers – mostly small near-elimination countries (e.g. Sao Tome and Principe 2024 (+202%)) where tiny counts swing wildly. (e) Region-wide cases rose 5.4% in 2020 versus 1.0% in 2019, consistent with COVID-19-era disruption.

## Figures
| | |
|---|---|
| ![trend](figures/01_total_burden_trend.png) | ![concentration](figures/02_burden_concentration.png) |
| ![nigeria](figures/03_nigeria_vs_region.png) | ![itn](figures/04_itn_vs_incidence.png) |
| ![change](figures/05_incidence_change_by_country.png) | ![anomalies](figures/06_anomaly_screen.png) |

![prevention](figures/07_prevention_coverage.png)

## Limitations
Modelled estimates; WHO African Region ≠ all of Africa; correlational analysis only; no covariates for rainfall, urbanisation, conflict, funding or drug/insecticide resistance; prevention data begin in 2015 for two of three indicators. The sister project [CodeAlpha_MalariaDataViz](https://github.com/Wes316/CodeAlpha_MalariaDataViz) turns the same data into a visual story.

## How to run
```bash
git clone https://github.com/Wes316/CodeAlpha_MalariaEDA.git && cd CodeAlpha_MalariaEDA
python -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python fetch_data.py                                    # optional: refresh the raw data
jupyter nbconvert --to notebook --execute --inplace malaria_eda.ipynb   # or open it in Jupyter
```
Outputs: figures are written to `figures/` and the numbers above to `data/key_findings.json`.

## Repository layout
```
data/who_gho_malaria_raw.csv   raw WHO GHO download
data/key_findings.json         numbers produced by the notebook
fetch_data.py                  reproducible download script
malaria_eda.ipynb              the analysis (executed)
figures/                       exported PNGs
video_script.md                script for the LinkedIn walkthrough
requirements.txt
```

---
*Completed for the CodeAlpha Data Analytics Internship (Task 2: Exploratory Data Analysis).*
