

import mysql.connector
import streamlit as st


class StudentMaster:
    def __init__(self, stu_id, stu_name, stu_major, stu_course, stu_gpa):
        self.stu_id = stu_id
        self.stu_name = stu_name
        self.stu_major = stu_major
        self.stu_course = stu_course
        self.stu_gpa = stu_gpa

    def to_tuple(self):
        return (self.stu_id, self.stu_name, self.stu_major,
                self.stu_course, self.stu_gpa)

    def to_dict(self):
        return {"stu_id": self.stu_id, "stu_name": self.stu_name,
                "stu_major": self.stu_major, "stu_course": self.stu_course,
                "stu_gpa": self.stu_gpa}



class FacultyMaster:
    def __init__(self, fac_id, fac_name, fac_department, fac_teaches_courses):
        self.fac_id = fac_id
        self.fac_name = fac_name
        self.fac_department = fac_department
        self.fac_teaches_courses = fac_teaches_courses

    def to_tuple(self):
        return (self.fac_id, self.fac_name, self.fac_department,
                self.fac_teaches_courses)

    def to_dict(self):
        return {"fac_id": self.fac_id, "fac_name": self.fac_name,
                "fac_department": self.fac_department,
                "fac_teaches_courses": self.fac_teaches_courses}


class Database:
    def __init__(self, host, user, password, db_name):
        self.host = host
        self.user = user
        self.password = password
        self.db_name = db_name

    def connect(self, with_db=True):
        return mysql.connector.connect(
            host=self.host,
            user=self.user,
            password=self.password,
            database=self.db_name if with_db else None,
        )

    def create_tables(self):
        # create the database first
        conn = self.connect(with_db=False)
        cur = conn.cursor()
        cur.execute(f"CREATE DATABASE IF NOT EXISTS {self.db_name}")
        conn.close()

        conn = self.connect()
        cur = conn.cursor()
        cur.execute("""
            CREATE TABLE IF NOT EXISTS student_master (
                stu_id     INT PRIMARY KEY,
                stu_name   VARCHAR(100),
                stu_major  VARCHAR(100),
                stu_course VARCHAR(100),
                stu_gpa    DECIMAL(3,2)
            )
        """)
        cur.execute("""
            CREATE TABLE IF NOT EXISTS faculty_master (
                fac_id              INT PRIMARY KEY,
                fac_name            VARCHAR(100),
                fac_department      VARCHAR(100),
                fac_teaches_courses VARCHAR(200)
            )
        """)
        conn.commit()
        conn.close()

    def save_students(self, students):
        conn = self.connect()
        cur = conn.cursor()
        for s in students:
            cur.execute("REPLACE INTO student_master VALUES (%s, %s, %s, %s, %s)",
                        s.to_tuple())
        conn.commit()
        conn.close()

    def save_faculty(self, faculty):
        conn = self.connect()
        cur = conn.cursor()
        for f in faculty:
            cur.execute("REPLACE INTO faculty_master VALUES (%s, %s, %s, %s)",
                        f.to_tuple())
        conn.commit()
        conn.close()

    def read_all(self, table):
        conn = self.connect()
        cur = conn.cursor(dictionary=True)   # each row comes back as a dict
        cur.execute(f"SELECT * FROM {table}")
        rows = cur.fetchall()
        conn.close()
        return rows


students = [
    StudentMaster(1, "Josh Rivera", "Computer Science", "Calculus I", 3.80),
    StudentMaster(2, "Maria Lopez", "Artificial Intelligence", "Data Structures", 3.65),
    StudentMaster(3, "Carlos Mendez", "Computer Science", "Python Programming", 3.20),
    StudentMaster(4, "Ana Torres", "Mathematics", "Linear Algebra", 3.90),
    StudentMaster(5, "Luis Herrera", "Information Systems", "Databases", 2.95),
]

faculty = [
    FacultyMaster(101, "Dr. Patricia Gomez", "Mathematics", "Calculus I"),
    FacultyMaster(102, "Dr. Roberto Diaz", "Computer Science", "Python Programming"),
    FacultyMaster(103, "Dr. Elena Castillo", "Computer Science", "Data Structures"),
    FacultyMaster(104, "Dr. Miguel Ortega", "Artificial Intelligence", "Machine Learning"),
    FacultyMaster(105, "Dr. Sofia Navarro", "Information Systems", "Databases"),
]



st.title("Student Master & Faculty Master")

st.sidebar.header("MySQL Connection")
host = st.sidebar.text_input("Host", "localhost")
user = st.sidebar.text_input("User", "root")
password = st.sidebar.text_input("Password", type="password")
db_name = st.sidebar.text_input("Database", "university_db")

db = Database(host, user, password, db_name)

if st.button("1) Create tables and save objects"):
    try:
        db.create_tables()
        db.save_students(students)
        db.save_faculty(faculty)
        st.success("Tables created and data saved!")
    except mysql.connector.Error as err:
        st.error(f"Database error: {err}")


st.subheader("Add a new student")
with st.form("student_form", clear_on_submit=True):
    t_id = st.text_input("Student ID (number)")
    t_name = st.text_input("Student name")
    t_major = st.text_input("Student major")
    t_course = st.text_input("Student course")
    t_gpa = st.text_input("Student GPA (example 3.5)")
    add_student = st.form_submit_button("Add student")

if add_student:
    try:
        new_student = StudentMaster(int(t_id), t_name, t_major, t_course, float(t_gpa))
        db.create_tables()
        db.save_students([new_student])
        st.success("Student saved!")
    except ValueError:
        st.error("ID must be a whole number and GPA must be a number.")
    except mysql.connector.Error as err:
        st.error(f"Database error: {err}")


st.subheader("Add a new faculty member")
with st.form("faculty_form", clear_on_submit=True):
    f_id = st.text_input("Faculty ID (number)")
    f_name = st.text_input("Faculty name")
    f_dept = st.text_input("Faculty department")
    f_courses = st.text_input("Courses taught")
    add_faculty = st.form_submit_button("Add faculty")

if add_faculty:
    try:
        new_faculty = FacultyMaster(int(f_id), f_name, f_dept, f_courses)
        db.create_tables()
        db.save_faculty([new_faculty])
        st.success("Faculty saved!")
    except ValueError:
        st.error("Faculty ID must be a whole number.")
    except mysql.connector.Error as err:
        st.error(f"Database error: {err}")


if st.button("2) Read from database and display"):
    try:
        st.subheader("Student Master")
        st.table(db.read_all("student_master"))

        st.subheader("Faculty Master")
        st.table(db.read_all("faculty_master"))
    except mysql.connector.Error as err:
        st.error(f"Database error: {err}. Run step 1 first.")