# Exposure Intelligence

A multimodal, explainable framework for Formula 1 sponsorship valuation and sponsor-level attribution (2000–2026), extending **PitWall Intelligence** (`https://github.com/DevDharmik/Pitwall-intelligence`).

## Overview

This repository implements the research pipeline for the M.Sc. Data Science thesis:
**"Exposure Intelligence: A Multimodal, Explainable Framework for Sponsorship ROI Valuation in Motorsport"** (University of Europe for Applied Sciences, Potsdam).

- **Foundation (`PitWall Intelligence`):** Modeled constructor sporting performance with gradient boosting ($R^2 = 0.976$, podium classifier AUC-ROC $= 0.928$) and team-level SHAP explainability, while treating sponsorship value through sporting results and without individual sponsor attribution.
- **Thesis Extension:** Adds a layered data design across the **2000–2026** seasons (treating 2026 as partial), a curated team-sponsor-season panel with `A`/`B`/`C` confidence flags, digital-attention proxies, sampled multimodal exposure indicators where lawfully usable, chronological rolling-origin evaluation, a media-equivalency-style heuristic benchmark (`H`), and sponsor-level SHAP + zero-exposure removal attribution.

## Research Questions

- **RQ1 (Exposure Measurement):** Can sponsor visibility and exposure—across livery visibility, broadcast/media presence, and social engagement—be quantified from available multimodal and media data, and does it predict sponsorship value beyond sporting performance?
- **RQ2 (Sponsor-Level Attribution):** Can SHAP be extended from team-level attribution to marginal sponsor-level attribution within a team's exposure profile, and how stable is that attribution across refits and time windows?
- **RQ3 (Benchmark Comparison):** How do the predictive accuracy, ranking quality, and interpretability of the proposed models (`M0`, `M1`, `M2`) compare against a traditional exposure-arithmetic benchmark (`H`)?

## Planned Architecture & Data Layers

1. **Performance Backbone (2000–2026):** Jolpica-F1 API (Ergast-compatible), cross-checked against Kaggle F1 data, with constructor lineage resolution (`lineage_id` + seasonal `entrant_name`) and era indicators.
2. **Sponsor Panel (2000–2026):** Curated team-sponsor-season records with `brand_id`, `parent_id`, category taxonomy, tier, placement, `A`/`B`/`C` confidence flags, and a `decision_log.csv`.
3. **Digital-Attention Proxies:** Google Trends (from 2004) and Wikimedia pageviews (from 2015, subject to audit) for teams, drivers, and sponsors.
4. **Race Timing & Telemetry Context:** FastF1 (from 2018) and OpenF1 (recent seasons) for session/competitiveness context.
5. **Multimodal Exposure Sample:** Lawfully usable imagery/media on a documented sample of races and seasons, evaluated on matched windows.

## Repository Structure

```text
Exposure-Intelligence/
├── .gitignore
├── pyproject.toml
├── LICENSE
├── README.md
├── data/
│   ├── raw/                   # Immutable raw snapshots, retrieval dates & checksums
│   ├── processed/             # Cleaned panels, lineage/brand maps, decision logs & splits
│   └── sample_multimodal/     # Documented, lawfully usable sample assets
├── src/
│   ├── __init__.py
│   ├── audit.py               # Data audit & Week 2 decision-gate checks
│   ├── entities.py            # Constructor lineages & sponsor brand/parent normalization
│   ├── features.py            # Feature assembly for M0, M1, and M2
│   ├── models.py              # Rolling-origin trainers & heuristic benchmark H
│   └── attribution.py         # Sponsor-grouped SHAP & zero-exposure removal
├── scripts/
│   └── run_pipeline.py        # Pipeline runner & smoke check
├── notebooks/
│   └── 01_data_audit_and_gate.ipynb
└── reports/
    ├── decision_log.csv
    ├── literature_search_log.csv
    └── figures/
