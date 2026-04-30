create or replace table hospital_summary as
with provincial as (
  select average_hours as provincial_average_hours
  from hospital_waits_clean
  where is_provincial = true
  limit 1
)
select
  h.hospital_name,
  h.average_hours,
  h.average_hours - p.provincial_average_hours as difference_from_provincial_hours,
  case
    when h.average_hours <= p.provincial_average_hours then 'at_or_below_provincial'
    when h.average_hours <= p.provincial_average_hours + 0.5 then 'moderately_above_provincial'
    else 'well_above_provincial'
  end as wait_band
from hospital_waits_clean h
cross join provincial p
where h.is_provincial = false
order by h.average_hours desc;

create or replace table wait_band_summary as
select
  wait_band,
  count(*) as hospital_count,
  round(avg(average_hours), 2) as average_hours
from hospital_summary
group by wait_band
order by hospital_count desc;
