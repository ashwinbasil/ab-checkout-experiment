import duckdb

for m in ["Oct", "Nov"]:
    p = f"data/processed/events_2019-{m}.parquet"
    print(m)
    print(duckdb.sql(
        f"select count(*) n, min(event_time) t0, max(event_time) t1, "
        f"count(distinct user_id) users from '{p}'"
    ).fetchall())
    print(duckdb.sql(
        f"select event_type, count(*) from '{p}' group by 1 order by 2 desc"
    ).fetchall())
    print(duckdb.sql(
        f"select count(*) filter (where category_code is null) null_cat, "
        f"count(*) filter (where brand is null) null_brand, "
        f"count(*) filter (where price is null or price <= 0) bad_price "
        f"from '{p}'"
    ).fetchall())