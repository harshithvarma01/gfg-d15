import pandas as pd
import sqlite3
import random
from datetime import datetime, timedelta

def generate_employees(n=100):
    first_names = ["Alice", "Bob", "Charlie", "Diana", "Ethan", "Fiona", "George", "Hannah"]
    last_names = ["Smith", "Johnson", "Williams", "Brown", "Jones", "Miller", "Davis", "Garcia"]
    departments = ["HR", "Engineering", "Sales", "Finance", "Marketing", "Support"]
    job_titles = ["Manager", "Engineer", "Analyst", "Specialist", "Director"]

    employees = []
    for i in range(1, n+1):
        employees.append({
            "employee_id": i,
            "first_name": random.choice(first_names),
            "last_name": random.choice(last_names),
            "email": f"user{i}@company.com",
            "phone_number": f"+91-9{random.randint(100000000,999999999)}",
            "hire_date": datetime(2015, 1, 1) + timedelta(days=random.randint(0, 365*8)),
            "job_title": random.choice(job_titles),
            "department": random.choice(departments),
            "salary": round(random.uniform(30000, 120000), 2),
            "manager_id": random.randint(1, n) if i > 1 else None
        })
    return pd.DataFrame(employees)

df_employees = generate_employees(50)
print("\n--- Sample Employees DataFrame ---")
print(df_employees.head())
conn = sqlite3.connect("employees.db")
df_employees.to_sql("employees", conn, if_exists="replace", index=False)

print("\n--- All Employees (first 5) ---")
print(pd.read_sql_query("SELECT * FROM employees LIMIT 5", conn))

print("\n--- Average Salary by Department ---")
print(pd.read_sql_query("SELECT department, AVG(salary) AS avg_salary FROM employees GROUP BY department", conn))

print("\n--- Employees with Salary > 100000 ---")
print(pd.read_sql_query("SELECT first_name, last_name, salary FROM employees WHERE salary > 100000", conn))

print("\n--- Count of Employees per Job Title ---")
print(pd.read_sql_query("SELECT job_title, COUNT(*) AS count FROM employees GROUP BY job_title", conn))

conn.close()
