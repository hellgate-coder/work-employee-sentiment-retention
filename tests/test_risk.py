import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import pandas as pd  # noqa: E402

from risk import score_text, summarize  # noqa: E402


def test_positive_and_negative_scores():
    assert score_text("great team and supportive managers") > 0
    assert score_text("long hours and burnout") < 0
    assert score_text("the office has chairs") == 0


def test_summary_has_one_row_per_group():
    df = pd.DataFrame({
        "company": ["A", "A", "B"], "function": ["Eng", "Sales", "Eng"],
        "review": ["great team", "burnout and long hours", "slow decisions"],
    })
    by_function, by_company = summarize(df)
    assert set(by_function.index) == {"Eng", "Sales"}
    assert set(by_company.index) == {"A", "B"}
