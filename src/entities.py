from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Iterable
import pandas as pd


CONFIDENCE_RANK = {"A": 3, "B": 2, "C": 1}

ALLOWED_TIERS = {"title", "principal", "major", "minor"}

ALLOWED_CATEGORIES = {
    "financial services",
    "technology and telecommunications",
    "automotive, fuel and lubricants",
    "consumer goods and retail",
    "travel, logistics and hospitality",
    "apparel and lifestyle",
    "tobacco and gambling",
    "other",
}

# Appendix D.4 constructor lineages (keys normalized to lowercase strings)
DEFAULT_LINEAGE_MAP: dict[str, str] = {
    # Jordan lineage
    "jordan": "jordan_lineage",
    "midland": "jordan_lineage",
    "spyker": "jordan_lineage",
    "spyker mf1": "jordan_lineage",
    "force india": "jordan_lineage",
    "racing point": "jordan_lineage",
    "aston martin": "jordan_lineage",
    # Minardi lineage
    "minardi": "minardi_lineage",
    "toro rosso": "minardi_lineage",
    "alphatauri": "minardi_lineage",
    "rb": "minardi_lineage",
    "rb f1 team": "minardi_lineage",
    "racing bulls": "minardi_lineage",
    # Stewart lineage
    "stewart": "stewart_lineage",
    "jaguar": "stewart_lineage",
    "red bull": "stewart_lineage",
    "red bull racing": "stewart_lineage",
    # BAR lineage
    "bar": "bar_lineage",
    "honda": "bar_lineage",
    "brawn": "bar_lineage",
    "brawn gp": "bar_lineage",
    "mercedes": "bar_lineage",
    # Benetton lineage
    "benetton": "benetton_lineage",
    "renault": "benetton_lineage",
    "lotus renault gp": "benetton_lineage",
    "lotus": "benetton_lineage",
    "lotus f1": "benetton_lineage",
    "alpine": "benetton_lineage",
    "alpine f1 team": "benetton_lineage",
    # Sauber lineage
    "sauber": "sauber_lineage",
    "bmw sauber": "sauber_lineage",
    "alfa romeo": "sauber_lineage",
    "alfa romeo racing": "sauber_lineage",
    "stake": "sauber_lineage",
    "kick sauber": "sauber_lineage",
    "sauber f1 team": "sauber_lineage",
    "audi": "sauber_lineage",
    # Other major/long-running constructors
    "ferrari": "ferrari_lineage",
    "scuderia ferrari": "ferrari_lineage",
    "mclaren": "mclaren_lineage",
    "williams": "williams_lineage",
    "toyota": "toyota_lineage",
    "haas": "haas_lineage",
    "haas f1 team": "haas_lineage",
}

DEFAULT_BRAND_MAP: dict[str, str] = {
    "claro": "claro",
    "telcel": "telcel",
    "telmex": "telmex",
    "mobil 1": "mobil_1",
}

DEFAULT_PARENT_MAP: dict[str, str] = {
    "claro": "america_movil",
    "telcel": "america_movil",
    "telmex": "america_movil",
    "mobil_1": "exxonmobil",
}


@dataclass(frozen=True)
class DecisionLogEntry:
    date: str
    entity_type: str
    raw_value: str
    mapped_to: str
    rule_applied: str
    notes: str = ""


def append_decision_log(entry: DecisionLogEntry, log_path: Path) -> None:
    """Append a single entity-resolution or coding decision to reports/decision_log.csv."""
    log_path.parent.mkdir(parents=True, exist_ok=True)
    row_df = pd.DataFrame([entry.__dict__])
    if log_path.exists() and log_path.stat().st_size > 0:
        row_df.to_csv(log_path, mode="a", header=False, index=False)
    else:
        row_df.to_csv(log_path, mode="w", header=True, index=False)


def resolve_constructor_lineages(
    df: pd.DataFrame,
    lineage_map: dict[str, str] | None = None,
    constructor_col: str = "constructor_name",
    entrant_col: str = "entrant_name",
    season_col: str = "season",
    owner_col: str = "owner_name",
    engine_col: str = "engine_supplier",
    title_sponsor_col: str = "title_sponsor_name",
) -> pd.DataFrame:
    """
    Map constructor names to canonical lineage_id while preserving seasonal entrant_name
    and flagging ownership, title-name, or engine-supplier changes across seasons.
    """
    mapping = {
        k.lower().strip(): v
        for k, v in (lineage_map if lineage_map is not None else DEFAULT_LINEAGE_MAP).items()
    }
    out = df.copy()

    if entrant_col not in out.columns and constructor_col in out.columns:
        out[entrant_col] = out[constructor_col]

    cleaned_ctor = out[constructor_col].astype(str).str.strip()
    out["lineage_id"] = cleaned_ctor.str.lower().map(mapping).fillna(
        cleaned_ctor.str.lower().str.replace(r"[^a-z0-9]+", "_", regex=True).str.strip("_")
        + "_lineage"
    )

    if season_col in out.columns:
        out = out.sort_values(["lineage_id", season_col, entrant_col]).reset_index(drop=True)
        change_flags = pd.Series(0, index=out.index, dtype=int)

        prev_lineage = out["lineage_id"].shift(1)
        prev_entrant = out[entrant_col].shift(1)
        same_lineage = out["lineage_id"] == prev_lineage

        change_flags = change_flags | (same_lineage & (out[entrant_col] != prev_entrant)).astype(int)

        for optional_col in (owner_col, engine_col, title_sponsor_col):
            if optional_col in out.columns:
                prev_val = out[optional_col].shift(1)
                change_flags = change_flags | (
                    same_lineage & (out[optional_col].fillna("") != prev_val.fillna(""))
                ).astype(int)

        out["ownership_change"] = change_flags
    else:
        out["ownership_change"] = 0

    return out


def normalize_sponsor_panel(
    panel_df: pd.DataFrame,
    brand_map: dict[str, str] | None = None,
    parent_map: dict[str, str] | None = None,
    allowed_confidences: Iterable[str] = ("A", "B"),
) -> pd.DataFrame:
    """
    Standardize sponsor brand/parent IDs, validate tier/category/confidence codes,
    and filter records to the requested confidence levels.
    """
    b_map = {
        k.lower().strip(): v
        for k, v in (brand_map if brand_map is not None else DEFAULT_BRAND_MAP).items()
    }
    p_map = {
        k.lower().strip(): v
        for k, v in (parent_map if parent_map is not None else DEFAULT_PARENT_MAP).items()
    }
    allowed = {c.upper().strip() for c in allowed_confidences}

    df = panel_df.copy()
    raw_sponsor = df["sponsor_name_original"].astype(str).str.strip()
    df["sponsor_name_original"] = raw_sponsor

    df["brand_id"] = raw_sponsor.str.lower().map(b_map).fillna(
        raw_sponsor.str.lower().str.replace(r"[^a-z0-9]+", "_", regex=True).str.strip("_")
    )
    df["parent_id"] = df["brand_id"].str.lower().map(p_map).fillna(df["brand_id"])

    df["tier"] = df["tier"].astype(str).str.lower().str.strip()
    df.loc[~df["tier"].isin(ALLOWED_TIERS), "tier"] = "minor"

    df["category"] = df["category"].astype(str).str.lower().str.strip()
    df.loc[~df["category"].isin(ALLOWED_CATEGORIES), "category"] = "other"

    df["confidence"] = df["confidence"].astype(str).str.upper().str.strip()
    df["confidence_rank"] = df["confidence"].map(CONFIDENCE_RANK).fillna(0).astype(int)

    return df[df["confidence"].isin(allowed)].reset_index(drop=True)
