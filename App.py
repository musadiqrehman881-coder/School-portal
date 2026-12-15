import sqlite3

# 1. ڈیٹا بیس بنانا اور کنیکٹ کرنا
conn = sqlite3.connect('school_portal.db')
cursor = conn.cursor()

# 2. اساتذہ، کورسز اور حاضری کے ٹیبلز بنانا
cursor.execute('''
CREATE TABLE IF NOT EXISTS teachers (
    teacher_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS courses (
    course_id INTEGER PRIMARY KEY AUTOINCREMENT,
    course_name TEXT NOT NULL,
    teacher_id INTEGER,
    FOREIGN KEY (teacher_id) REFERENCES teachers (teacher_id)
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS attendance (
    attendance_id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_name TEXT NOT NULL,
    course_id INTEGER,
    date TEXT NOT NULL,
    status TEXT NOT NULL
)
''')

# 3. ڈیٹا شامل کرنے کے فنکشنز
def add_teacher(name, email):
    cursor.execute("INSERT INTO teachers (name, email) VALUES (?, ?)", (name, email))
    conn.commit()
    print(f"استاد '{name}' کا ریکارڈ محفوظ ہو گیا ہے۔")

def add_course(course_name, teacher_id):
    cursor.execute("INSERT INTO courses (course_name, teacher_id) VALUES (?, ?)", (course_name, teacher_id))
    conn.commit()
    print(f"کورس '{course_name}' شامل کر دیا گیا ہے۔")

def mark_attendance(student_name, course_id, date, status):
    cursor.execute("INSERT INTO attendance (student_name, course_id, date, status) VALUES (?, ?, ?, ?)", 
                   (student_name, course_id, date, status))
    conn.commit()
    print(f"{student_name} کی حاضری ({status}) لگ گئی ہے۔")

# --- سافٹ ویئر کو ٹیسٹ کرنا ---
# نیا استاد شامل کریں
add_teacher("ڈاکٹر شاد محمد", "shad@university.edu.pk")

# کورس شامل کریں
add_course("Programming Fundamentals", 1)

# طالب علم کی حاضری لگائیں
mark_attendance("مصدق رحمان", 1, "2026-12-15", "Present")

# ڈیٹا بیس بند کریں
conn.close()
