import duckdb

q = """
select date_trunc('day', event_time)::date d,
       count(*) filter (where event_type='view') views,
       count(*) filter (where event_type='cart') carts,
       count(*) filter (where event_type='purchase') purchases,
       round(count(*) filter (where event_type='cart') * 100.0
             / nullif(count(*) filter (where event_type='view'), 0), 2) cart_pct
from read_parquet('data/processed/events_2019-*.parquet')
group by 1 order by 1
"""
for r in duckdb.sql(q).fetchall():
    print(*r)

q2 = """
select strftime(event_time, '%Y-%m') m,
       count(distinct user_id) users,
       count(distinct user_id) filter (where event_type='cart') cart_users,
       count(distinct user_id) filter (where event_type='purchase') buyers
from read_parquet('data/processed/events_2019-*.parquet')
group by 1 order by 1
"""
print(duckdb.sql(q2).fetchall())