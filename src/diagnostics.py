import duckdb

con = duckdb.connect()
con.execute("SET memory_limit='4GB'")
con.execute("SET temp_directory='data/processed/.duckdb_tmp'")
src = "read_parquet('data/processed/events_2019-*.parquet')"

print("A. heavy users by day (Nov 10 to 20)")
q = f"""
with u as (
  select date_trunc('day', event_time)::date d, user_id, count(*) n
  from {src}
  where event_time >= '2019-11-10' and event_time < '2019-11-21'
  group by 1, 2
)
select d, count(*) users, sum(n) events,
       round(sum(n) * 1.0 / count(*), 1) ev_per_user,
       max(n) max_events,
       count(*) filter (where n >= 500) heavy_users,
       round(100.0 * coalesce(sum(n) filter (where n >= 500), 0) / sum(n), 1) heavy_share_pct
from u group by 1 order by 1
"""
for r in con.sql(q).fetchall():
    print(*r)

print("B. purchase sessions that also had a cart event, by day")
q = f"""
with s as (
  select date_trunc('day', event_time)::date d, user_session,
         bool_or(event_type = 'purchase') p, bool_or(event_type = 'cart') c
  from {src}
  group by 1, 2
)
select d, count(*) filter (where p) purchase_sessions,
       round(100.0 * count(*) filter (where p and c)
             / nullif(count(*) filter (where p), 0), 1) pct_with_cart
from s group by 1 order by 1
"""
for r in con.sql(q).fetchall():
    print(*r)