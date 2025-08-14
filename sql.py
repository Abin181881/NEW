import mysql.connector
from datetime import date
from dotenv import load_dotenv
import os
load_dotenv()
# python code including sql
db = mysql.connector.connect(
    host=os.getenv("DB_HOST"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    database=os.getenv("DB_NAME")
)
cursor = db.cursor()
def show_students():
    cursor.execute("SELECT student_id, name, roll_no FROM student")
    students = cursor.fetchall()
    print("\nStudent List:")
    for sid, name, roll in students:
        print(f"ID: {sid}, Name: {name}, Roll No: {roll}")
def mark_attendance():
    today = date.today().strftime("%Y-%m-%d")
    show_students()
    print("\nMark Attendance (Enter 'p' for present, 'a' for absent):")
    cursor.execute("SELECT student_id FROM student")
    student_ids = [sid[0] for sid in cursor.fetchall()]

    for sid in student_ids:
        status = input(f"Student ID {sid}: ").lower()
        if status == 'p':
            status_str = 'present'
        elif status == 'a':
            status_str = 'absent'
        else:
            print("Invalid input, skipping...")
            continue
        cursor.execute("""
            SELECT id FROM attendence 
            WHERE student_id = %s AND date = %s
        """, (sid, today))
        existing = cursor.fetchone()

        if existing:

            cursor.execute("""
                UPDATE attendence 
                SET status = %s 
                WHERE student_id = %s AND date = %s
            """, (status_str, sid, today))
            print(f"Updated attendance for student {sid} to {status_str}")
        else:

            cursor.execute("""
                INSERT INTO attendence (student_id, date, status)
                VALUES (%s, %s, %s)
            """, (sid, today, status_str))
            print(f"Marked new attendance for student {sid} as {status_str}")

    db.commit()
    print("\nAttendance updated successfully.\n")

def view_attendance():
    cursor.execute("""
        SELECT s.name, s.roll_no, a.date, a.status 
        FROM attendence a 
        JOIN student s ON a.student_id = s.student_id
        ORDER BY a.date DESC, s.roll_no
    """)
    records = cursor.fetchall()
    print("\nAttendance Records:")
    for name, roll, att_date, status in records:
        print(f"{att_date} - {name} ({roll}): {status}")
def main():
    while True:
        print("\n--- Attendance System ---")
        print("1. Show Student List")
        print("2. Mark Attendance")
        print("3. View Attendance")
        print("4. Exit")
        choice = input("Select an option: ")
        if choice == '1':
            show_students()
        elif choice == '2':
            mark_attendance()
        elif choice == '3':
            view_attendance()
        elif choice == '4':
            break
        else:
            print("Invalid choice. Try again.")

    cursor.close()
    db.close()
if __name__ == "__main__":
    main()


