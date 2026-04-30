create or replace table kpis as
with hospital_only as (
  select *
  from hospital_waits_clean
  where is_provincial = false
),
provincial as (
  select average_hours as provincial_average_hours
  from hospital_waits_clean
  where is_provincial = true
  limit 1
),
trend_ranked as (
  select
    month,
    average_hours,
    row_number() over (order by month desc) as recency_rank
  from provincial_trend_clean
),
trend_delta as (
  select
    latest.average_hours - previous.average_hours as month_over_month_change_hours
  from trend_ranked latest
  join trend_ranked previous on previous.recency_rank = 2
  where latest.recency_rank = 1
)
select 'provincial_average_hours' as metric, provincial_average_hours as value from provincial
union all
select 'median_hospital_average_hours', median(average_hours) from hospital_only
union all
select 'p90_hospital_average_hours', quantile_cont(average_hours, 0.90) from hospital_only
union all
select 'hospital_variation_gap_hours', max(average_hours) - min(average_hours) from hospital_only
union all
select 'share_hospitals_above_provincial_avg', avg(case when h.average_hours > p.provincial_average_hours then 1.0 else 0.0 end)
from hospital_only h cross join provincial p
union all
select 'month_over_month_change_hours', month_over_month_change_hours from trend_delta
union all
select 'reported_hospital_count', count(*) from hospital_only;
