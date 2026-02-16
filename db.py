import duckdb
import pandas as pd

def execute_query(sql):
    con = duckdb.connect("analytics.duckdb")
    df = con.execute(sql).fetchdf()
    con.close()
    return df
