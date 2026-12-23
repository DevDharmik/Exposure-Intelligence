# Exposure Intelligence

M.Sc. Data Science thesis, University of Europe for Applied Sciences, Potsdam.

**Status:** early setup. Only constructor and sponsor name mapping (`entities.py`) is implemented. There are no results yet.

## Question

Does a Formula 1 team's sponsor mix help explain its revenue growth beyond performance and last year's revenue?

This design is a revision of the original proposal and is pending supervisor approval.

## Scope

| Data | Window | Source |
| --- | --- | --- |
| Results and standings | 2000–2026 (2026 is the latest season) | Jolpica F1 API |
| Sponsors (title and principal first) | 2000–2026 | Team releases, archived sites, press |
| Team revenue (target) | 2000–2025, availability to be verified | Companies House accounts |
| Public attention (separate run) | from 2016 | Wikipedia page views |

Revenue covers UK-registered team companies only. It includes prize money, so it is not a measure of sponsorship value alone.

## Method

1. Naive baselines (last year's revenue, last year's growth).
2. Ridge regression, then gradient boosting, on log revenue growth.
3. Expanding-window evaluation: train on the past, test one later year at a time.
4. SHAP by sponsor category, with a stability check. Attributions describe the model, not cause and effect.

## Structure

```text
data/raw/          downloaded files (not committed)
data/processed/    generated tables (not committed)
data/reference/    hand-collected revenue and sponsor tables, one source per row
notebooks/         data audit and exploration
reports/           decision log, literature log, figures
src/exposure_intelligence/   code
tests/             tests
```

## Setup

```bash
python -m venv .venv
source .venv/bin/activate    # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
pytest
```

## Related work

Follows the [PitWall Intelligence](https://github.com/DevDharmik/Pitwall-intelligence) capstone, which predicts constructor championship points and builds a performance-based index.

## Licence

See [LICENSE](LICENSE).
