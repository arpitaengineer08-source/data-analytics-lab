# Marketing Campaign Performance & Incrementality

**End-to-end analytics · Python · Pandas · DuckDB · SQL · Experiment analysis**

A marketing measurement project that evaluates campaign cost, conversion, revenue efficiency and randomized experiment outcomes. It deliberately distinguishes descriptive ROAS from incremental lift: a campaign can show high attributed revenue without proving causal impact.

## Business questions
- Which channels have the lowest cost per acquisition?
- What are conversion rate, revenue per user and attributed ROAS?
- Does the treatment group outperform the control group?
- What is the absolute and relative conversion lift?
- How uncertain is the estimated treatment effect?

## Reproduce
```bash
pip install -r requirements.txt
python src/generate_data.py
python src/analyze.py
python -m unittest discover -s tests -v
```

The generator produces deterministic synthetic campaign and randomized experiment data. It is not real advertising-platform data.

## Measurement definitions
- Conversion rate = conversions / assigned users.
- CPA = spend / conversions.
- ROAS = attributed revenue / spend; this is descriptive attribution, not causal incrementality.
- Absolute experiment lift = treatment conversion rate − control conversion rate.
- Relative lift = absolute lift / control conversion rate.

The experiment uses a two-proportion z-test as a simple large-sample comparison. Always inspect sample sizes and confidence intervals; do not interpret a p-value as the probability that the null hypothesis is true.

## Files
- `src/generate_data.py` — synthetic campaign and experiment tables
- `src/analyze.py` — channel KPIs and experiment comparison
- `sql/marketing_queries.sql` — DuckDB reporting queries
- `tests/` — metric tests

## Limitations
Attribution can double-count touchpoints and is sensitive to attribution windows. The experiment simulation assumes randomized assignment and does not model interference, noncompliance or multiple-testing corrections. Real-world campaign decisions require spend reconciliation and experiment design review.
