import sqlite3


conn = sqlite3.connect("1.db")
cursor = conn.cursor()


cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER NOT NULL,
    major TEXT NOT NULL
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS courses (
    course_id INTEGER PRIMARY KEY AUTOINCREMENT,
    course_name TEXT NOT NULL,
    instructor TEXT NOT NULL
)
""")
3

conn.commit()

def add_student():
    name = input("Ім'я студента: ")
    age = int(input("Вік студента: "))
    major = input("Спеціальність: ")
    cursor.execute("INSERT INTO students (name, age, major) VALUES (?, ?, ?)", (name, age, major))
    conn.commit()
    print("Студента додано.")

def add_course():
    course_name = input("Назва курсу: ")
    instructor = input("Викладач: ")
    cursor.execute("INSERT INTO courses (course_name, instructor) VALUES (?, ?)", (course_name, instructor))
    conn.commit()
    print("Курс додано.")

def list_students():
    cursor.execute("SELECT * FROM students")
    for row in cursor.fetchall():
        print(row)

def list_courses():
    cursor.execute("SELECT * FROM courses")
    for row in cursor.fetchall():
        print(row)

def register_student_to_course():
    list_students()
    student_id = int(input("ID студента: "))
    list_courses()
    course_id = int(input("ID курсу: "))
    cursor.execute("INSERT INTO enrollments (student_id, course_id) VALUES (?, ?)", (student_id, course_id))
    conn.commit()
    print("✅ Студента зареєстровано на курс.")

def students_in_course():
    list_courses()
    course_id = int(input("ID курсу: "))
    cursor.execute("""
    SELECT students.id, students.name, students.age, students.major
    FROM students
    JOIN enrollments ON students.id = enrollments.student_id
    WHERE enrollments.course_id = ?
    """, (course_id,))
    results = cursor.fetchall()
    if results:
        for row in results:
            print(row)
    else:
        print("На цьому курсі немає студентів.")

while True:
    print("\n1. Додати нового студента")
    print("2. Додати новий курс")
    print("3. Показати список студентів")
    print("4. Показати список курсів")
    print("5. Зареєструвати студента на курс")
    print("6. Показати студентів на конкретному курсі")
    print("7. Вийти")

    choice = input("Оберіть опцію (1-7): ")

    if choice == "1":
        add_student()
    elif choice == "2":
        add_course()
    elif choice == "3":
        list_students()
    elif choice == "4":
        list_courses()
    elif choice == "5":
        register_student_to_course()
    elif choice == "6":
        students_in_course()
    elif choice == "7":
        break
    else:
        print("Некоректний вибір. Введіть число від 1 до 7.")

conn.close()
