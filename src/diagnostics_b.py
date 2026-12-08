import duckdb

con = duckdb.connect()
con.execute("SET memory_limit='4GB'")
src = "read_parquet('data/processed/events_2019-*.parquet')"
days = ["2019-10-02", "2019-10-08", "2019-10-16", "2019-10-22",
        "2019-11-05", "2019-11-10", "2019-11-20", "2019-11-25"]
dl = ", ".join(f"'{d}'" for d in days)

q = f"""
with s as (
  select date_trunc('day', event_time)::date d, user_session,
         bool_or(event_type = 'purchase') p,
         bool_or(event_type = 'cart') c
  from {src}
  where date_trunc('day', event_time)::date in ({dl})
  group by 1, 2
)
select d,
       count(*) filter (where p) purchase_sessions,
       count(*) filter (where c) cart_sessions,
       round(100.0 * count(*) filter (where p and c)
             / nullif(count(*) filter (where p), 0), 1) pct_purch_with_cart,
       round(100.0 * count(*) filter (where p and c)
             / nullif(count(*) filter (where c), 0), 1) pct_cart_with_purch
from s group by 1 order by 1
"""
for r in con.sql(q).fetchall():
    print(*r)