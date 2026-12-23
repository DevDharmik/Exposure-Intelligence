# Exposure Intelligence

**Explaining Formula 1 team revenue growth through performance, sponsor mix and public attention**

![Python](https://img.shields.io/badge/python-3.11%2B-blue)
![Status](https://img.shields.io/badge/status-early%20development-orange)
![License](https://img.shields.io/badge/license-MIT-green)

M.Sc. Data Science thesis, University of Europe for Applied Sciences, Potsdam.

## Overview

Formula 1 teams depend heavily on commercial partners, yet public evidence on what moves a team's revenue is limited. This project builds a reproducible, explainable analysis from public data: does a team's sponsor mix help explain its revenue growth beyond sporting performance and the previous year's revenue?

> The design is a revision of the original thesis proposal and is pending supervisor approval.

## Research questions

1. Do sponsor-portfolio structure and public attention improve out-of-sample prediction of revenue growth?
2. Are sponsor-category attributions stable across model refits and time windows?
3. How do the models compare with naive baselines?

## Project status

| Component | Status |
| --- | --- |
| Constructor and sponsor name mapping | First version, under review |
| Revenue table | Not started |
| Performance data pipeline | Not started |
| Sponsor panel | Not started |
| Modelling and attribution | Not started |

No results are available yet.

## Data

| Dataset | Window | Source |
| --- | --- | --- |
| Results and standings | 2000–2026 | [Jolpica F1 API](https://github.com/jolpica/jolpica-f1) |
| Sponsors (title and principal first) | 2000–2026 | Team releases, archived sites, press |
| Team revenue (target) | 2000–2025, availability to be verified | [Companies House](https://find-and-update.company-information.service.gov.uk/) |
| Public attention | July 2015 onwards | Wikipedia page views |

Every hand-collected record carries its source URL.

## Method

- **Target:** log revenue growth per team and year.
- **Models:** naive baselines, then ridge regression, then gradient boosting.
- **Evaluation:** expanding window (train on past years, test on the next), reported with MAE and RMSE.
- **Explainability:** SHAP by sponsor category, with stability checks.

## Repository structure

```text
├── data/
│   ├── raw/          # downloaded files (not committed)
│   ├── processed/    # generated tables (not committed)
│   └── reference/    # hand-collected revenue and sponsor tables
├── notebooks/        # data audit and exploration
├── reports/          # decision log, literature log, figures
├── src/exposure_intelligence/
└── tests/
```

## Getting started

```bash
git clone https://github.com/DevDharmik/Exposure-Intelligence.git
cd Exposure-Intelligence
python -m venv .venv
source .venv/bin/activate    # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
pytest
```

## Limitations

- The revenue target covers UK-registered team companies only, so some teams are excluded.
- Revenue includes prize money and other income; it is not a measure of sponsorship value alone.
- Company accounts differ in scope and accounting period, which limits comparability.
- The sample is small, so findings are exploratory.
- Model attributions describe associations, not causal effects.

## Related work

This project follows [PitWall Intelligence](https://github.com/DevDharmik/Pitwall-intelligence), a capstone on Formula 1 constructor performance that predicts championship points and builds a performance-based index.

## Author

**Dharmik Champaneri** · [Portfolio](https://devdharmik.github.io) · [GitHub](https://github.com/DevDharmik)

## Licence

Code is released under the [MIT License](LICENSE). Third-party data remains subject to its providers' terms.
