from pathlib import Path

import pandas as pd
import streamlit as st

import sys
sys.path.insert(0, str(Path(__file__).parent / "src"))
from risk import summarize

st.set_page_config(page_title="Sentiment Risk (demo)", layout="wide")
st.title("Employee Sentiment & Retention Risk (demo)")
st.caption("Lexicon scoring of 1,500 synthetic reviews. Company and function names are invented.")

df = pd.read_csv(Path(__file__).parent / "data" / "sample_reviews.csv")
by_function, by_company = summarize(df)

st.subheader("Negative share by function")
st.bar_chart(by_function["negative_share"])
st.dataframe(by_function.round(3), width="stretch")

st.subheader("Negative share by company")
st.bar_chart(by_company["negative_share"])
st.dataframe(by_company.round(3), width="stretch")
