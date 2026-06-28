# objective: Build a complete CRUD script for managing a student roster.
# Create a file called student_roster.py
# 1)Create a SQLite database called school.db with a students table containing:
# id (primary key, autoincrement)
# name (text, not null)
# grade (integer, not null)
# gpa (real)
import sqlite3
connection = sqlite3.connect("school.db")
cursor = connection.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS students(
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               name TEXT NOT NULL,
               grade INTEGER NOT NULL,
               gpa REAL)""")
connection.commit()
# 2) Write functions for each CRUD operation:
# add_student(name, grade, gpa) - inserts a new student
def add_student(name, grade, gpa):
    cursor.execute("""
      INSERT INTO students (name, grade, gpa)
      VALUES(?, ?, ?)""", (name, grade, gpa))
    connection.commit()

# get_all_students() - returns all students
def get_all_students(): 
    cursor.execute("""
      SELECT * FROM students""")
    for row in cursor.fetchall():
     print(f"ID: {row[0]} | NAME: {row[1]} | GRADE: {row[2]} | GPA: {row [3]}")

# get_student_by_id(student_id) - returns a single student
def get_student_by_id(student_id):
   cursor.execute("SELECT * FROM students WHERE id = ?,(student_id,)")
   row = cursor.fetchone()
   if row:
        print(f"\n id:  {student_id} -> name: {row[1]}, gpa: {row[3]}")
        return row
   else:
        print(f"\n there is no such {student_id}")
        return None
# update_student_gpa(student_id, new_gpa) - updates a student's GPA
def update_student_gpa(student_id, new_gpa):
   cursor.execute("UPDATE students SET gpa = ? WHERE id = ?", (new_gpa, student_id))
   connection.commit()
   print(f"✓ update the GPA for[{student_id}] to: {new_gpa}")
# delete_student(student_id) - removes a student
def delete_student(student_id):
   cursor.execute("DELETE FROM students WHERE id = ?",(student_id,))
   connection.commit() 
   print(f"✗ remove the student [{student_id}]")

# 3) In your main block, demonstrate each function:
# Add at least 4 students
# Print all students
# Update one student's GPA
# Delete one student
# Print all students again to confirm changes
cursor.execute("DELETE FROM students") 
connection.commit()

print("=== start managing the student ===")
add_student("John", 90, 18.15)
add_student("Jack", 70, 14.22)
add_student("Rachail", 50, 10.75)
add_student("Ashley", 88, 16.95)

get_all_students()


print("\n[upgate the data]")
update_student_gpa(2, 19)

print("\n[delete one data]")
delete_student(4)

print("\n=== confirm final changes===")
get_all_students()

connection.close()


