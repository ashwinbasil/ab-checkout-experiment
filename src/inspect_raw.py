import duckdb

for m in ["Oct", "Nov"]:
    p = f"data/raw/2019-{m}.csv"
    print(p)
    print(duckdb.sql(f"describe select * from read_csv('{p}')").fetchall())
    print(duckdb.sql(
        f"select count(*), min(event_time), max(event_time), count(distinct user_id) "
        f"from read_csv('{p}')"
    ).fetchall())
    