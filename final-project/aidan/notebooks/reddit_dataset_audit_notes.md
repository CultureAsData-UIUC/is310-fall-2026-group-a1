# Initial audit notes: kaggle_RC_2019-05.csv

## What is in the file
- Rows: 1,000,000
- Columns: subreddit, body, controversiality, score
- Unique subreddits: 40
- Comments per subreddit: 25,000 to 25,000
- Missing values: none in the four columns

## Findings
- Controversiality flag = 1: 29,583 (2.96%)
- Negative scores: 49,789
- Zero scores: 43,228
- Median score: 2
- Median comment length: 15 words
- Mean comment length: 29.05 words

## Audit interpretation
All 40 subreddits contribute exactly 25,000 comments. This equal allocation makes comparisons between subreddit samples convenient, but it does not represent each subreddit's actual share of Reddit activity. The CSV contains only four fields and lacks timestamps, author identifiers, post titles, and thread relationships. Those omissions limit the ability to study change over time, reconstruct conversational context, or connect comments to specific posts.

The controversiality field is binary and should not be treated as a complete measure of disagreement. Likewise, Reddit score is a measure of voting outcome at the time represented in the dataset, not a direct measure of sentiment or comment quality.

## Important verification
The CSV alone does not prove the exact collection dates, subreddit-selection rationale, or filtering rules. Confirm those details in the Kaggle dataset description before including them as facts in the final README.
