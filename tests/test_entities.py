import pandas as pd

from exposure_intelligence.entities import resolve_constructor_lineages


def test_renamed_team_keeps_one_lineage():
    df = pd.DataFrame(
        {"constructor_name": ["Brawn", "Mercedes"], "season": [2009, 2010]}
    )
    assert set(resolve_constructor_lineages(df)["lineage_id"]) == {"bar_lineage"}
