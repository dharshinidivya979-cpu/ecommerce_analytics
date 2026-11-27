from pathlib import Path
import sqlite3

project_dir = Path(__file__).resolve().parent
database_path = project_dir / "ecommerce_analytics.db"

connection = sqlite3.connect(database_path)
connection.row_factory = sqlite3.Row
setup_sql = (project_dir / "ecommerce_analytics.sql").read_text(encoding="utf-8")
connection.executescript(setup_sql)

def run(title, sql, limit=12):
    print(f"\n{title}")
    print("-" * 100)
    rows = connection.execute(sql).fetchall()
    if rows:
        print(" | ".join(rows[0].keys()))
        for row in rows[:limit]:
            print(" | ".join("NULL" if value is None else str(value) for value in row))
        if len(rows) > limit:
            print(f"... {len(rows) - limit} more rows")
    print(f"Rows: {len(rows)}")

run("Overall Average Sales", "SELECT sale_id, employee_name, sale_amount, AVG(sale_amount) OVER() AS average_sales FROM sales")
run("Overall Total Sales", "SELECT employee_name, sale_amount, SUM(sale_amount) OVER() AS total_sales FROM sales")
run("Employee Partition Totals", "SELECT employee_name, sale_amount, SUM(sale_amount) OVER(PARTITION BY employee_name) AS employee_total FROM sales")
run("Running Sales by Date", "SELECT sale_id, employee_name, sale_amount, SUM(sale_amount) OVER(ORDER BY sale_date) AS running_sales FROM sales")
run("ROW_NUMBER - Highest Sales", "SELECT employee_name, sale_amount, ROW_NUMBER() OVER(ORDER BY sale_amount DESC) AS row_number FROM sales")
run("RANK - Highest Sales", "SELECT employee_name, sale_amount, RANK() OVER(ORDER BY sale_amount DESC) AS sales_rank FROM sales")
run("DENSE_RANK - Highest Sales", "SELECT employee_name, sale_amount, DENSE_RANK() OVER(ORDER BY sale_amount DESC) AS dense_rank FROM sales")
run("LAG - Previous Sale", "SELECT sale_date, sale_amount, LAG(sale_amount) OVER(ORDER BY sale_date) AS previous_sale FROM sales")
run("LEAD - Next Sale", "SELECT sale_date, sale_amount, LEAD(sale_amount) OVER(ORDER BY sale_date) AS next_sale FROM sales")
run("FIRST_VALUE - Highest Sale", "SELECT employee_name, sale_amount, FIRST_VALUE(sale_amount) OVER(ORDER BY sale_amount DESC) AS highest_sale FROM sales")
run("LAST_VALUE - Lowest Sale", "SELECT employee_name, sale_amount, LAST_VALUE(sale_amount) OVER(ORDER BY sale_amount ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) AS lowest_sale FROM sales")
run("Running Total", "SELECT sale_date, sale_amount, SUM(sale_amount) OVER(ORDER BY sale_date, sale_id ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS running_total FROM sales")
run("Moving Average - 3 Rows", "SELECT sale_date, sale_amount, AVG(sale_amount) OVER(ORDER BY sale_date, sale_id ROWS BETWEEN 2 PRECEDING AND CURRENT ROW) AS moving_average FROM sales")
run("PERCENT_RANK", "SELECT employee_name, sale_amount, PERCENT_RANK() OVER(ORDER BY sale_amount) AS percentage_rank FROM sales")
run("NTILE - Four Sales Groups", "SELECT employee_name, sale_amount, NTILE(4) OVER(ORDER BY sale_amount DESC) AS sales_group FROM sales")
run("Top Five Sales", "SELECT * FROM (SELECT employee_name, sale_amount, ROW_NUMBER() OVER(ORDER BY sale_amount DESC) AS rn FROM sales) ranked_sales WHERE rn <= 5")
run("Highest Sale for Each Employee", "SELECT * FROM (SELECT employee_name, sale_amount, MAX(sale_amount) OVER(PARTITION BY employee_name) AS highest_sale FROM sales) result WHERE sale_amount = highest_sale")
run("Top Three Sales in Each Category", "SELECT * FROM (SELECT category, employee_name, sale_amount, DENSE_RANK() OVER(PARTITION BY category ORDER BY sale_amount DESC) AS sales_rank FROM sales) result WHERE sales_rank <= 3")
run("Employee Running Sales", "SELECT employee_name, sale_date, sale_amount, SUM(sale_amount) OVER(PARTITION BY employee_name ORDER BY sale_date, sale_id) AS employee_running_total FROM sales")
run("Employee Total Sales Ranking", "SELECT employee_name, total_sales, DENSE_RANK() OVER(ORDER BY total_sales DESC) AS employee_rank FROM (SELECT employee_name, SUM(sale_amount) AS total_sales FROM sales GROUP BY employee_name) employee_totals")

print("\nDatabase:", database_path)
connection.close()
