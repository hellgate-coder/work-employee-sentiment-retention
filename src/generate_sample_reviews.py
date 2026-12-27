"""Create synthetic employee reviews. The text and companies are invented for this demo."""
import random
from pathlib import Path

import pandas as pd

COMPANIES = ["Acme Software", "Northwind Tech", "Blue Harbor Labs", "Summit Cloud", "Lattice Data"]
FUNCTIONS = ["Engineering", "Data", "Sales", "Support", "Marketing"]
POSITIVE = ["great team and supportive managers", "good learning opportunities", "flexible hours and fair pay",
            "strong mission and clear goals", "friendly people and helpful colleagues"]
NEGATIVE = ["long hours and little work-life balance", "burnout during release weeks", "unclear promotion path",
            "slow decisions and too many meetings", "low pay compared to the market"]


def make_reviews(n=1500, seed=7):
    rng = random.Random(seed)
    rows = []
    for _ in range(n):
        company = rng.choice(COMPANIES)
        function = rng.choice(FUNCTIONS)
        negative_share = 0.25 + 0.25 * (function == "Engineering") + 0.1 * (company == "Summit Cloud")
        if rng.random() < negative_share:
            text = f"{rng.choice(NEGATIVE)}, {rng.choice(POSITIVE)}"
        else:
            text = f"{rng.choice(POSITIVE)}, {rng.choice(NEGATIVE)}"
        rows.append({"company": company, "function": function, "review": text})
    return pd.DataFrame(rows)


if __name__ == "__main__":
    out = Path(__file__).resolve().parents[1] / "data" / "sample_reviews.csv"
    make_reviews().to_csv(out, index=False)
    print(f"wrote {out}")
