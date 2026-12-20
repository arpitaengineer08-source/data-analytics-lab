-- Bellabeat / Fitbit daily activity analysis
-- Expected: daily_activity(id, activity_date, total_steps, total_distance, calories)
-- Optional: sleep_day(id, sleep_date, total_minutes_asleep, total_time_in_bed)

-- 1. Daily activity summary
SELECT activity_date,
       COUNT(DISTINCT id) AS active_users,
       ROUND(AVG(total_steps), 0) AS avg_steps,
       ROUND(AVG(total_distance), 2) AS avg_distance,
       ROUND(AVG(calories), 0) AS avg_calories
FROM daily_activity
GROUP BY activity_date
ORDER BY activity_date;

-- 2. Weekday activity patterns
SELECT DAYNAME(activity_date) AS weekday,
       DAYOFWEEK(activity_date) AS weekday_number,
       ROUND(AVG(total_steps), 0) AS avg_steps,
       ROUND(AVG(total_distance), 2) AS avg_distance
FROM daily_activity
GROUP BY weekday, weekday_number
ORDER BY weekday_number;

-- 3. User-level activity segments (descriptive thresholds)
WITH user_average AS (
    SELECT id, AVG(total_steps) AS avg_daily_steps
    FROM daily_activity
    GROUP BY id
)
SELECT CASE
           WHEN avg_daily_steps < 5000 THEN 'Low activity'
           WHEN avg_daily_steps < 10000 THEN 'Moderate activity'
           ELSE 'High activity'
       END AS activity_segment,
       COUNT(*) AS users,
       ROUND(AVG(avg_daily_steps), 0) AS mean_daily_steps
FROM user_average
GROUP BY activity_segment
ORDER BY mean_daily_steps;

-- 4. Sleep summary (run only when sleep_day is loaded)
SELECT
    ROUND(AVG(total_minutes_asleep), 1) AS avg_minutes_asleep,
    ROUND(AVG(total_time_in_bed), 1) AS avg_minutes_in_bed,
    ROUND(AVG(total_time_in_bed - total_minutes_asleep), 1) AS avg_awake_minutes
FROM sleep_day;
