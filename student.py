from database import connect_db

def add_student(name, roll, dept, marks):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO students (name, roll, department, marks) VALUES (?, ?, ?, ?)",
        (name, roll, dept, marks)
    )
    conn.commit()
    conn.close()

def view_students():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students")
    records = cursor.fetchall()
    conn.close()
    return records

def delete_student(roll):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM students WHERE roll = ?", (roll,))
    conn.commit()
    conn.close()