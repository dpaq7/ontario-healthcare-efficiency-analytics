create or replace table hospital_waits_clean as
select
  trim("hospital_name") as hospital_name,
  cast("average_hours" as double) as average_hours,
  case when lower(trim("hospital_name")) = 'ontario' then true else false end as is_provincial
from read_csv_auto('data/processed/hospital_waits.csv')
where "hospital_name" is not null
  and "average_hours" is not null;

create or replace table provincial_trend_clean as
select
  cast("month" as varchar) as month,
  cast("average_hours" as double) as average_hours
from read_csv_auto('data/processed/provincial_trend.csv')
where "month" is not null
  and "average_hours" is not null;
