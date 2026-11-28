import sqlite3

DB_NAME = "school.db"


def initialize_database():
    """Create the students table if it does not already exist."""
    create_table_sql = """
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        grade INTEGER NOT NULL,
        gpa REAL
    );
    """
    with sqlite3.connect(DB_NAME) as conn:
        conn.execute(create_table_sql)


def add_student(name, grade, gpa):
    """Insert a new student record and return the newly created student ID."""
    insert_sql = "INSERT INTO students (name, grade, gpa) VALUES (?, ?, ?);"
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.execute(insert_sql, (name, grade, gpa))
        return cursor.lastrowid


def get_all_students():
    """Return all student records from the students table."""
    select_sql = "SELECT id, name, grade, gpa FROM students ORDER BY id;"
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.execute(select_sql)
        return cursor.fetchall()


def get_student_by_id(student_id):
    """Return a single student tuple matching student_id, or None if not found."""
    select_sql = "SELECT id, name, grade, gpa FROM students WHERE id = ?;"
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.execute(select_sql, (student_id,))
        return cursor.fetchone()


def update_student_gpa(student_id, new_gpa):
    """Update a student's GPA by ID and return True if a row was updated."""
    update_sql = "UPDATE students SET gpa = ? WHERE id = ?;"
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.execute(update_sql, (new_gpa, student_id))
        return cursor.rowcount > 0


def delete_student(student_id):
    """Delete a student record by ID and return True if a row was deleted."""
    delete_sql = "DELETE FROM students WHERE id = ?;"
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.execute(delete_sql, (student_id,))
        return cursor.rowcount > 0


def print_students(students, heading="Current Roster"):
    """Print student records cleanly using data returned by get_all_students()."""
    print(f"\n=== {heading} ===")
    if not students:
        print("No students found.")
        return

    for student_id, name, grade, gpa in students:
        gpa_text = f"{gpa:.2f}" if gpa is not None else "None"
        print(f"ID: {student_id} | NAME: {name} | GRADE: {grade} | GPA: {gpa_text}")


if __name__ == "__main__":
    # Reset table before running the demo so repeated executions stay clean
    with sqlite3.connect(DB_NAME) as conn:
        conn.execute("DROP TABLE IF EXISTS students;")
    initialize_database()

    # CREATE: Add 4 students with realistic grade levels (9-12) and GPAs (0.0-4.0)
    student_1_id = add_student("Maya Lin", 10, 3.75)
    student_2_id = add_student("Liam Carter", 11, 3.10)
    student_3_id = add_student("Sofia Patel", 12, 3.92)
    student_4_id = add_student("Noah Brooks", 9, 2.85)

    # READ: Display all students and fetch one record by ID
    print_students(get_all_students(), "Initial Student Roster")
    print(f"\nLookup by ID ({student_2_id}): {get_student_by_id(student_2_id)}")

    # UPDATE: Update GPA and verify via get_student_by_id()
    gpa_updated = update_student_gpa(student_2_id, 3.45)
    print(f"\nUpdated GPA for ID {student_2_id}: {gpa_updated}")
    print(f"Verified after update: {get_student_by_id(student_2_id)}")

    # DELETE: Remove one student and confirm the updated roster
    row_deleted = delete_student(student_4_id)
    print(f"\nDeleted student ID {student_4_id}: {row_deleted}")
    print_students(get_all_students(), "Final Student Roster")


