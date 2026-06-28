
from sqlalchemy import create_engine, String, ForeignKey, Table, Column, Integer
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship, Session
from typing import List

engine = create_engine("sqlite:///school_enrollment.db", echo=False)

class Base(DeclarativeBase):
    pass

# ==========================================
# 1. ASSOCIATION TABLE (Many-to-Many)
# ==========================================
# This bridges the Student and Course relationship
student_courses = Table(
    "student_courses",
    Base.metadata,
    Column("student_id", Integer, ForeignKey("students.id", ondelete="CASCADE"), primary_key=True),
    Column("course_id", Integer, ForeignKey("courses.id", ondelete="CASCADE"), primary_key=True),
)

# ==========================================
# 2. MODELS
# ==========================================

class Department(Base):
    __tablename__ = "departments"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    
    # One-to-Many: Department -> Teachers
    teachers: Mapped[List["Teacher"]] = relationship(back_populates="department")

    def __repr__(self) -> str:
        return f"Department(name='{self.name}')"


class Teacher(Base):
    __tablename__ = "teachers"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    
    # Foreign Key points to the __tablename__ ("departments"), not the class name
    department_id: Mapped[int] = mapped_column(ForeignKey("departments.id"), nullable=False)
    
    # Relationships
    department: Mapped["Department"] = relationship(back_populates="teachers")
    # One-to-Many: Teacher -> Courses (No secondary table needed here)
    courses: Mapped[List["Course"]] = relationship(back_populates="teacher")

    def __repr__(self) -> str:
        return f"Teacher(name='{self.name}')"


class Course(Base):
    __tablename__ = "courses"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(100), nullable=False)
    
    # Foreign Key points to __tablename__ ("teachers")
    teacher_id: Mapped[int] = mapped_column(ForeignKey("teachers.id"), nullable=False)
    
    # Relationships
    teacher: Mapped["Teacher"] = relationship(back_populates="courses")
    # Many-to-Many: Course <-> Student using the association table
    students: Mapped[List["Student"]] = relationship(secondary=student_courses, back_populates="courses")

    def __repr__(self) -> str:
        return f"Course(title='{self.title}')"


class Student(Base):
    __tablename__ = "students"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    email: Mapped[str] = mapped_column(String(150), unique=True, nullable=False)
    
    # Many-to-Many: Student <-> Course using the association table
    courses: Mapped[List["Course"]] = relationship(secondary=student_courses, back_populates="students")

    def __repr__(self) -> str:
        return f"Student(name='{self.name}', email='{self.email}')"

# Create all tables in the SQLite database
Base.metadata.create_all(engine)


with Session(engine) as session:
    # 1. Create Departments
    coding = Department(name="Python Engineering")
    database = Department(name="Database Administration")

    # 2. Create Teachers and assign them directly to Departments
    john = Teacher(name="John Stewart", department=coding)
    ada = Teacher(name="Ada Lovelace", department=coding)
    grace = Teacher(name="Grace Hopper", department=database)
    linus = Teacher(name="Linus Torvalds", department=database)

    # 3. Create Courses and assign them to Teachers
    py_basics = Course(title="Introduction to Python 3", teacher=john)
    py_advanced = Course(title="Advanced AI & Automation Pipeline", teacher=ada)
    sql_basics = Course(title="Relational Database Foundations", teacher=grace)
    sql_tuning = Course(title="Query Optimization & Index Tuning", teacher=grace)
    os_kernel = Course(title="Systems Architecture & Storage", teacher=linus)

    # 4. Create Students
    student1 = Student(name="Alice Smith", email="alice@example.com")
    student2 = Student(name="Bob Jones", email="bob@example.com")
    student3 = Student(name="Charlie Brown", email="charlie@example.com")
    student4 = Student(name="Diana Prince", email="diana@example.com")
    student5 = Student(name="Evan Wright", email="evan@example.com")
    student6 = Student(name="Fiona Gallagher", email="fiona@example.com")

    # 5. Populate Many-to-Many Enrollments using .courses.append() or assignment lists
    # Alice is ambitious: taking Python Basics, Advanced AI, and SQL Basics
    alice_courses = [py_basics, py_advanced, sql_basics]
    student1.courses.extend(alice_courses)

    # Bob is focusing on databases
    student2.courses.extend([sql_basics, sql_tuning])

    # Charlie is taking basic tracks
    student3.courses.extend([py_basics, sql_basics])

    # Diana is diving deep into specialized topics
    student4.courses.extend([py_advanced, os_kernel])

    # Evan and Fiona take a single class each to round out the requirements
    student5.courses.append(py_basics)
    student6.courses.append(os_kernel)

    # 6. Add everything to the session and commit
    # Because of the relationships, adding the core objects cascade-adds the child entities
    session.add_all([coding, database])  # Cascade chains catch teachers & courses
    session.add_all([student1, student2, student3, student4, student5, student6])
    
    session.commit()

print("Database successfully populated with sample relationships!")

with Session(engine) as session:
    # ------------------------------------------------------------------
    # 1. Print each department and its teachers
    # ------------------------------------------------------------------
    print("=== 1. Departments and Their Teachers ===")
    departments = session.query(Department).all()
    for dept in departments:
        teacher_names = [t.name for t in dept.teachers]
        teachers_str = ", ".join(teacher_names) if teacher_names else "None"
        print(f"Department: {dept.name}\n  └─ Teachers: {teachers_str}")
    print("\n" + "="*50 + "\n")

    # ------------------------------------------------------------------
    # 2. Print each teacher and the courses they teach
    # ------------------------------------------------------------------
    print("=== 2. Teachers and Their Courses ===")
    teachers = session.query(Teacher).all()
    for teacher in teachers:
        course_titles = [c.title for c in teacher.courses]
        courses_str = ", ".join(course_titles) if course_titles else "No assigned courses"
        print(f"Teacher: {teacher.name}\n  └─ Courses: {courses_str}")
    print("\n" + "="*50 + "\n")

    # ------------------------------------------------------------------
    # 3. Print each course with its enrolled students
    # ------------------------------------------------------------------
    print("=== 3. Courses and Enrolled Students ===")
    courses = session.query(Course).all()
    for course in courses:
        student_names = [s.name for s in course.students]
        students_str = ", ".join(student_names) if student_names else "No students enrolled"
        print(f"Course: {course.title}\n  └─ Enrolled: {students_str}")
    print("\n" + "="*50 + "\n")

    # ------------------------------------------------------------------
    # 4. Print each student and the courses they're enrolled in
    # ------------------------------------------------------------------
    print("=== 4. Students and Their Enrolled Courses ===")
    students = session.query(Student).all()
    for student in students:
        course_titles = [c.title for c in student.courses]
        courses_str = ", ".join(course_titles) if course_titles else "Not enrolled in any classes"
        print(f"Student: {student.name}\n  └─ Schedule: {courses_str}")
    print("\n" + "="*50 + "\n")

    # ------------------------------------------------------------------
    # 5. Find and print any course with more than 3 students
    # ------------------------------------------------------------------
    print("=== 5. Popular Courses (More than 3 Students) ===")
    # Method using Python side length comparison
    popular_courses = [c for c in session.query(Course).all() if len(c.students) > 3]

    if popular_courses:
        for course in popular_courses:
            print(f"Course: {course.title} ({len(course.students)} students)")
    else:
        print("No courses currently have more than 3 students.")
