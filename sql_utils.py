import duckdb

def validate_sql(sql):
    try:
        con = duckdb.connect("analytics.duckdb")
        con.execute("EXPLAIN " + sql)
        con.close()
        return True, None
    except Exception as e:
        return False, str(e)
    