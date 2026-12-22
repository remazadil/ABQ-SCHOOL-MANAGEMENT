# REMAZ ADIL - 24F26217
from flask import Flask
import sqlite3
app = Flask(__name__)

def connect_db():
   conn = sqlite3.connect("school.db")
   conn.row_factory = sqlite3.Row
   return conn

def create_database():
   conn = connect_db()
   conn.execute("""
       CREATE TABLE IF NOT EXISTS teachers (
           teacher_id INTEGER PRIMARY KEY,
           teacher_name TEXT NOT NULL,
           department TEXT,
           phone_number TEXT,
           salary REAL
       )
   """)
   conn.execute("""
       CREATE TABLE IF NOT EXISTS teacher_attendance (
           attendance_id INTEGER PRIMARY KEY,
           teacher_id INTEGER,
           attendance_date TEXT,
           attendance_status TEXT,
           FOREIGN KEY (teacher_id) REFERENCES teachers(teacher_id)
       )
   """)
   teachers = [
       (2001, "Aisha Al Balushi", "Mathematics", "91234501", 850),
       (2002, "Khalid Al Hinai", "Science", "91234502", 920),
       (2003, "Maryam Al Shukaili", "English", "91234503", 880),
       (2004, "Salim Al Maawali", "ICT", "91234504", 950),
       (2005, "Noor Al Jabri", "Arabic", "91234505", 870),
       (2006, "Hamed Al Farsi", "Physical Education", "91234506", 820),
       (2007, "Fatma Al Riyami", "Social Studies", "91234507", 890),
       (2008, "Yaqoub Al Kindi", "Chemistry", "91234508", 940),
       (2009, "Sara Al Lawati", "Biology", "91234509", 910),
       (2010, "Omar Al Busaidi", "Art", "91234510", 800)
   ]
   conn.executemany("""
       INSERT OR IGNORE INTO teachers
       VALUES (?, ?, ?, ?, ?)
   """, teachers)
   attendance = [
       (3001, 2001, "2026-12-01", "Present"),
       (3002, 2002, "2026-12-01", "Present"),
       (3003, 2003, "2026-12-01", "Late"),
       (3004, 2004, "2026-12-01", "Present"),
       (3005, 2005, "2026-12-01", "Absent"),
       (3006, 2006, "2026-12-01", "Present"),
       (3007, 2007, "2026-12-01", "Present"),
       (3008, 2008, "2026-12-01", "Late"),
       (3009, 2009, "2026-12-01", "Present"),
       (3010, 2010, "2026-12-01", "Present"),
       (3011, 2001, "2026-12-02", "Present"),
       (3012, 2002, "2026-12-02", "Absent"),
       (3013, 2003, "2026-12-02", "Present"),
       (3014, 2004, "2026-12-02", "Present"),
       (3015, 2005, "2026-12-02", "Present"),
       (3016, 2006, "2026-12-02", "Late"),
       (3017, 2007, "2026-12-02", "Present"),
       (3018, 2008, "2026-12-02", "Present"),
       (3019, 2009, "2026-12-02", "Absent"),
       (3020, 2010, "2026-12-02", "Present")
   ]
   conn.executemany("""
       INSERT OR IGNORE INTO teacher_attendance
       VALUES (?, ?, ?, ?)
   """, attendance)
   conn.execute("""
       CREATE VIEW IF NOT EXISTS teacher_public_view AS
       SELECT teacher_id, teacher_name, department
       FROM teachers
   """)
   conn.commit()
   conn.close()

@app.route("/")
def home():
   return """
<h1>ABQ School Management System</h1>
<h2>Task 2(c)</h2>
<a href="/teachers">Teachers</a><br><br>
<a href="/attendance">Teacher Attendance</a><br><br>
<a href="/teacher_view">Teacher Public View</a>
   """

@app.route("/teachers")
def teachers_page():
   conn = connect_db()
   records = conn.execute("SELECT * FROM teachers").fetchall()
   conn.close()
   result = "<h1>Teachers</h1>"
   result += "<table border='1' cellpadding='8'>"
   result += """
<tr>
<th>ID</th>
<th>Name</th>
<th>Department</th>
<th>Phone Number</th>
<th>Salary</th>
</tr>
   """
   for teacher in records:
       result += f"""
<tr>
<td>{teacher['teacher_id']}</td>
<td>{teacher['teacher_name']}</td>
<td>{teacher['department']}</td>
<td>{teacher['phone_number']}</td>
<td>{teacher['salary']}</td>
</tr>
       """
   result += "</table><br><a href='/'>Back to Home</a>"
   return result

@app.route("/attendance")
def attendance_page():
   conn = connect_db()
   records = conn.execute(
       "SELECT * FROM teacher_attendance ORDER BY attendance_id"
   ).fetchall()
   conn.close()
   result = "<h1>Teacher Attendance</h1>"
   result += "<table border='1' cellpadding='8'>"
   result += """
<tr>
<th>Attendance ID</th>
<th>Teacher ID</th>
<th>Date</th>
<th>Status</th>
</tr>
   """
   for attendance in records:
       result += f"""
<tr>
<td>{attendance['attendance_id']}</td>
<td>{attendance['teacher_id']}</td>
<td>{attendance['attendance_date']}</td>
<td>{attendance['attendance_status']}</td>
</tr>
       """
   result += "</table><br><a href='/'>Back to Home</a>"
   return result

@app.route("/teacher_view")
def teacher_view_page():
   conn = connect_db()
   records = conn.execute(
       "SELECT * FROM teacher_public_view"
   ).fetchall()
   conn.close()
   result = "<h1>Teacher Public View</h1>"
   result += "<p>Phone numbers and salaries are not displayed.</p>"
   result += "<table border='1' cellpadding='8'>"
   result += """
<tr>
<th>Teacher ID</th>
<th>Teacher Name</th>
<th>Department</th>
</tr>
   """
   for teacher in records:
       result += f"""
<tr>
<td>{teacher['teacher_id']}</td>
<td>{teacher['teacher_name']}</td>
<td>{teacher['department']}</td>
</tr>
       """
   result += "</table><br><a href='/'>Back to Home</a>"
   return result

if __name__ == "__main__":
   create_database()
   app.run(debug=True)