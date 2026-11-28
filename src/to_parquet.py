import duckdb

con = duckdb.connect()
con.execute("SET memory_limit='4GB'")
con.execute("SET preserve_insertion_order=false")

for m in ["Oct", "Nov"]:
    src = f"data/raw/2019-{m}.csv"
    dst = f"data/processed/events_2019-{m}.parquet"
    print(f"converting {src}")
    con.execute(
        f"COPY (SELECT * FROM read_csv('{src}')) "
        f"TO '{dst}' (FORMAT parquet, COMPRESSION zstd)"
    )
    print(f"done {dst}")