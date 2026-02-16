from crewai import Crew, Task
from agents.sql_agent import create_sql_agent
from agents.analyst_agent import create_analyst_agent
from agents.report_agent import create_report_agent
from db import execute_query
from sql_utils import validate_sql
import re


def run_analytics(query):

    schema_info = """
    TABLE customers(customer_id, name, city, segment)
    TABLE products(product_id, product_name, category, price)
    TABLE sales(order_id, customer_id, product_id, order_date, quantity)
    TABLE targets(month, target_revenue)

    RELATIONS:
    sales.customer_id = customers.customer_id
    sales.product_id = products.product_id

    revenue = quantity * price
    month = strftime(order_date, '%Y-%m')

    ONLY SELECT queries allowed.
    """

    sql_agent = create_sql_agent()

    sql_task = Task(
        description=f"""
        {schema_info}

        USER QUESTION:
        {query}

        Return ONLY valid DuckDB SQL.
        """,
        expected_output="Valid SQL query",
        agent=sql_agent
    )

    crew_sql = Crew(agents=[sql_agent], tasks=[sql_task])
    sql_output = crew_sql.kickoff()

    sql_query = sql_output.raw.strip()
    sql_query = re.sub(r"```.*?```", "", sql_query, flags=re.DOTALL).strip()

    if ";" in sql_query:
        sql_query = sql_query.split(";")[0] + ";"

    is_valid, error = validate_sql(sql_query)

    attempt = 0
    while not is_valid and attempt < 2:
        fix_task = Task(
            description=f"""
            SQL:
            {sql_query}

            Error:
            {error}

            Fix SQL.
            Return ONLY corrected SQL.
            """,
            expected_output="Corrected SQL",
            agent=sql_agent
        )

        fix_crew = Crew(agents=[sql_agent], tasks=[fix_task])
        fix_output = fix_crew.kickoff()

        sql_query = fix_output.raw.strip()
        is_valid, error = validate_sql(sql_query)
        attempt += 1

    if not is_valid:
        raise Exception("SQL generation failed.")

    df = execute_query(sql_query)

    if df.empty:
        return df, "⚠ No data found."

    analyst = create_analyst_agent()
    reporter = create_report_agent()

    analysis_task = Task(
        description=f"Analyze this data:\n{df.head(20).to_string()}",
        expected_output="Business insights",
        agent=analyst
    )

    report_task = Task(
        description="Write executive summary.",
        expected_output="Final report",
        agent=reporter
    )

    crew_analysis = Crew(
        agents=[analyst, reporter],
        tasks=[analysis_task, report_task]
    )

    report_output = crew_analysis.kickoff()

    return df, report_output.raw
