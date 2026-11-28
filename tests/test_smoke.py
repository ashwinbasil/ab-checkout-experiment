import duckdb


def test_duckdb_runs():
    assert duckdb.sql("select 1 + 1").fetchall()[0][0] == 2
