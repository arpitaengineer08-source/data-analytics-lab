# Bellabeat — Fitness Usage Analysis

**Case study · Python · Pandas · SQL · Data Visualization**

An exploratory analysis of wearable fitness-tracker data to understand activity, sleep and usage patterns. The case study uses the public FitBit Fitness Tracker dataset and frames findings as product and engagement questions.

## Business questions
- How active are users across the week?
- What relationships appear between steps, distance and calories?
- How do sleep duration and activity vary across users and days?
- Are there distinct usage patterns that could inform engagement features?

## Workflow
1. Inspect and clean daily activity and sleep records.
2. Check duplicate records, missing values and user coverage.
3. Aggregate activity by user, date and weekday.
4. Explore distributions and relationships between activity metrics.
5. Translate descriptive findings into cautious product recommendations.

## SQL input
The starter SQL expects a normalized table `daily_activity` with:
`id` (user identifier), `activity_date` (DATE), `total_steps`, `total_distance`, `calories`.

Optional sleep analysis expects `sleep_day(id, sleep_date, total_minutes_asleep, total_time_in_bed)`.

## Run queries
Load the normalized CSV files into DuckDB as `daily_activity` and, when available, `sleep_day`; then run `sql/fitness_usage_analysis.sql`.

## Data source
Fitbit Fitness Tracker dataset, made available through the [Kaggle dataset listing](https://www.kaggle.com/datasets/arashnic/fitbit). Check the dataset's license and source terms before redistribution.

## Limitations
The dataset is small and historical, with a limited number of consenting users. It is not representative of all wearable-device customers. Correlation does not establish causation, and product recommendations should be validated with larger, more representative data.
