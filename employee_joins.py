# Objective: Build a multi-table database and write JOIN queries to answer business questions.

#1) Create an in-memory SQLite database with three tables:
# departments: id, name, location
# employees: id, name, role, salary, department_id (foreign key)
# projects: id, title, employee_id (foreign key — the project lead)
import sqlite3
connection = sqlite3.connect(":memory:")
cursor = connection.cursor()
cursor.execute("PRAGMA foreign_keys = ON;")
cursor.execute("""
    CREATE TABLE departments(
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               name TEXT NOT NULL,
               location TEXT NOT NULL)""")
cursor.execute("""
    CREATE TABLE employees(
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               name TEXT NOT NULL,
               role TEXT NOT NULL,
               salary REAL NOT NULL,
               department_id INTEGER,
               FOREIGN KEY (department_id) REFERENCES departments(id))""")
cursor.execute("""
    CREATE TABLE projects(
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               title TEXT NOT NULL,
               employee_id INTEGER,
               FOREIGN KEY (employee_id) REFERENCES employees(id))""")
#2) Populate with sample data:
# At least 3 departments
# At least 8 employees across different departments (at least one department should have 3+ employees)
# At least 4 projects (some employees should lead projects, some should not)
departments = [
    (1, "Engineering", "Illinois" ),
    (2, "Administration", "New York" ),
    (3, "Production", "Kentucky" )
]
cursor.executemany(
    "INSERT INTO departments(id, name, location) VALUES (?, ?, ?)",departments)
employees = [
    (1, "John Stewart", "Engineer", 85000, 1),
    (2, "Jack Andro", "Managerr", 125000, 2),
    (3, "Sara Mvtah", "Associate", 37000, 3),
    (4, "Sara Mvtah", "Associate", 37000, 1),
    (5, "Narmin Hasan", "Engineer", 95000, 1),
    (6, "Ahmed Ravi", "Managerr", 135000, 2),
    (7, "Raja Ali", "Associate", 41000, 3),
    (8, "Ilham Noa", "Associate", 42000, 3)
]
cursor.executemany(
    "INSERT INTO employees(id, name, role, salary, department_id) VALUES (?, ?, ?, ?, ?)",employees)
projects = [
    (1, "AI For Entertainment", 1),
    (2, "AI For Medcine", 5),
    (3, "AI For Agriculture", 1),
    (4, "AI For Sport", 6)
]
cursor.executemany(
    "INSERT INTO projects(id, title, employee_id) VALUES (?, ?, ?)",projects)

connection.commit()
#3) Write and run these queries:
# Query 1: List all employees with their department name (INNER JOIN)
cursor.execute("""
    SELECT employees.name, departments.name 
    FROM employees
    INNER JOIN departments ON employees.department_id = departments.id
""")
print("=== Employees and Their Departments ===")
for row in cursor.fetchall():
    print(f"Employee: {row[0]} | Department: {row[1]}")

# Query 2: List all departments, even those with no employees (LEFT JOIN)
cursor.execute("""
    SELECT departments.name, employees.name
    FROM departments
    LEFT JOIN employees ON departments.id = employees.department_id
""")

print("=== All Departments (and their employees, if any) ===")
for row in cursor.fetchall():
    employee_name = row[1] if row[1] is not None else "No Employees"
    print(f"Department: {row[0]} -> Employee: {employee_name}")

# Query 3: List all employees and the projects they lead, including employees who don't lead any project (LEFT JOIN)
cursor.execute("""
    SELECT employees.name, projects.title
    FROM employees
    LEFT JOIN projects ON employees.id = projects.employee_id
""")

print("=== Employees and the Projects They Lead ===")
for row in cursor.fetchall():
    project_title = row[1] if row[1] is not None else "Not leading any project"
    print(f"Employee: {row[0]} | Project: {project_title}")
# Query 4: Find employees who don't lead any project (LEFT JOIN + IS NULL)
cursor.execute("""
    SELECT employees.name
    FROM employees
    LEFT JOIN projects ON employees.id = projects.employee_id 
    WHERE projects.employee_id IS NULL
""")

print("=== Employees Who Do Not Lead Any Project ===")
for row in cursor.fetchall():
    print(f"- {row[0]}")

# Query 5: List all projects with the project lead's name AND their department name (requires joining 3 tables)
cursor.execute("""
    SELECT projects.title, employees.name, departments.name
    FROM projects
    LEFT JOIN employees ON projects.employee_id = employees.id
    LEFT JOIN departments ON employees.department_id = departments.id 
    
""")
print("=== Projects with Lead and Department ===")
for row in cursor.fetchall():
    print(f"Project: {row[0]} | Lead: {row[1]} | Dept: {row[2]}")

connection.close()