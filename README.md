# Employee Sentiment & Retention Risk (demo)

A working demo that scores employee review text with a word lexicon and summarizes the share of negative reviews by job function and by company.

**Status:** demo. It runs on 1,500 synthetic reviews written for this demo (the company and function names are invented). It does not use Glassdoor data, an LLM, or a trained model, and it does not reproduce any results from the original project.

## How it works

1. **Score:** each review gets a score from -1 to 1, from the share of positive and negative words it contains.
2. **Summarize:** reviews are grouped by function and by company. The table shows review count, average score, and the share of negative reviews.

## Run it

```bash
pip install -r requirements.txt
python src/generate_sample_reviews.py   # writes data/sample_reviews.csv
python src/risk.py                      # prints the summaries
pytest -q tests
```

## What the sample output shows

The sample groups differ by only a few percentage points, and the generator's built-in difference between functions is not clearly visible in the output. Treat the numbers as a check that the code runs, not as a finding about any company.

## Limits

- Word counting misses negation and context. "Not great" counts as positive.
- The lexicon is small and hand-picked.
- Groups with few reviews give unstable shares.

## Live app

Runs as a Streamlit app. To host it on Streamlit Community Cloud: sign in at share.streamlit.io with GitHub, choose **New app**, select this repository, branch `main`, and main file `app.py`.

Live link: [add after deployment]

## Run the app locally

```bash
pip install -r requirements.txt
streamlit run app.py
```
