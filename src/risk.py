"""Score reviews with a small word lexicon and summarize retention risk by function and company.

This is a lexicon method (counts of positive and negative phrases), not an LLM or a trained model.
"""
import re

import pandas as pd

POSITIVE_WORDS = {"great", "good", "supportive", "helpful", "friendly", "flexible", "fair", "strong", "clear",
                  "learning", "opportunities", "pay", "mission", "team"}
NEGATIVE_WORDS = {"long", "burnout", "unclear", "slow", "little", "low", "too", "many", "meetings", "stress",
                  "balance", "poor", "unfair"}


def score_text(text):
    tokens = re.findall(r"[a-z]+", text.lower())
    pos = sum(t in POSITIVE_WORDS for t in tokens)
    neg = sum(t in NEGATIVE_WORDS for t in tokens)
    if pos + neg == 0:
        return 0.0
    return (pos - neg) / (pos + neg)


def summarize(df):
    scored = df.copy()
    scored["score"] = scored["review"].map(score_text)
    scored["negative"] = scored["score"] < 0
    by_function = (scored.groupby("function")
                   .agg(reviews=("score", "size"), avg_score=("score", "mean"), negative_share=("negative", "mean"))
                   .sort_values("negative_share", ascending=False))
    by_company = (scored.groupby("company")
                  .agg(reviews=("score", "size"), avg_score=("score", "mean"), negative_share=("negative", "mean"))
                  .sort_values("negative_share", ascending=False))
    return by_function, by_company


if __name__ == "__main__":
    from pathlib import Path
    base = Path(__file__).resolve().parents[1]
    df = pd.read_csv(base / "data" / "sample_reviews.csv")
    by_function, by_company = summarize(df)
    print("Negative share by function\n", by_function.round(3), "\n")
    print("Negative share by company\n", by_company.round(3))
