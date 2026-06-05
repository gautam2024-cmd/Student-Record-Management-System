import sqlite3

conn = sqlite3.connect("students.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    branch TEXT,
    cgpa REAL
)
""")

while True:
    print("\n===== Student Record Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Enter Name: ")
        branch = input("Enter Branch: ")
        cgpa = float(input("Enter CGPA: "))

        cursor.execute(
            "INSERT INTO students(name, branch, cgpa) VALUES (?, ?, ?)",
            (name, branch, cgpa)
        )
        conn.commit()
        print("Student Added Successfully!")

    elif choice == "2":
        cursor.execute("SELECT * FROM students")
        records = cursor.fetchall()

        for row in records:
            print(row)

    elif choice == "3":
        name = input("Enter Student Name: ")
        cursor.execute(
            "SELECT * FROM students WHERE name=?",
            (name,)
        )

        result = cursor.fetchall()

        if result:
            for row in result:
                print(row)
        else:
            print("Student Not Found")

    elif choice == "4":
        break

    else:
        print("Invalid Choice")

conn.close()
