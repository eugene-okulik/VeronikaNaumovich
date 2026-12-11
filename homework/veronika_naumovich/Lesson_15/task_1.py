import pymysql as mysql
import datetime

db = mysql.connect(
    user='st-onl',
    password='AVNS_tegPDkI5BlB2lW5eASC',
    host='db-mysql-fra1-09136-do-user-7651996-0.b.db.ondigitalocean.com',
    port=25060,
    database='st-onl'
)

cursor = db.cursor(mysql.cursors.DictCursor)

query = "INSERT INTO students (name, second_name) VALUES (%s, %s)"
cursor.execute(query, ('Игорь', 'Игнатьев'))
student_id = cursor.lastrowid
print(f"Добавлен студент с ID: {student_id}")

query = "INSERT INTO books (title, taken_by_student_id) VALUES (%s, %s)"
values = [
    ('SQL для профессионалов', student_id),
    ('Базы данных. Проектирование.', student_id)
]
cursor.executemany(query, values)

query = "INSERT INTO `groups` (title, start_date, end_date) VALUES (%s, %s, %s)"
cursor.execute(query,
               ('пи-999',
                datetime.date(2027, 2, 1), datetime.date(2027, 10, 1)))
group_id = cursor.lastrowid
query = "UPDATE students SET group_id = %s WHERE id = %s"
cursor.execute(query, (group_id, student_id))

subjects_titles = ['Базы данных', 'Программирование']
subject_ids = []
query = "INSERT INTO subjects (title) VALUES (%s)"
for title in subjects_titles:
    cursor.execute(query, (title,))
    subject_ids.append(cursor.lastrowid)

lessons_data = [
    ('Введение в SQL', 0),
    ('JOIN', 0),
    ('Основы Python', 1),
    ('Функции', 1)
]
all_lessons = []
query = "INSERT INTO lessons (title, subject_id) VALUES (%s, %s)"
for pair in lessons_data:
    title = pair[0]
    subj_index = pair[1]
    real_subject_id = subject_ids[subj_index]
    cursor.execute(query, (title, real_subject_id))
    new_lesson_id = cursor.lastrowid
    all_lessons.append(new_lesson_id)

query = "INSERT INTO marks (value, lesson_id, student_id) VALUES (%s, %s, %s)"
marks_data = [(5, lesson_id, student_id) for lesson_id in all_lessons]
cursor.executemany(query, marks_data)

db.commit()

print("--- 1. Все оценки студента ---")
query = """
SELECT
marks.id,
students.name,
students.second_name,
subjects.title AS subject,
lessons.title AS lesson,
marks.value
FROM marks
JOIN students ON students.id = marks.student_id
JOIN lessons ON lessons.id = marks.lesson_id
JOIN subjects ON subjects.id = lessons.subject_id
WHERE marks.student_id = %s
"""
cursor.execute(query, [student_id])
for student in cursor.fetchall():
    print(
        f"Студент: {student['name']} "
        f"| Предмет: {student['subject']} | Занятие: {student['lesson']} | Оценка: {student['value']}"
    )

print("--- 2. Все книги студента ---")
query = "SELECT title FROM books WHERE taken_by_student_id = %s"
cursor.execute(query, [student_id])
for book in cursor.fetchall():
    print(f"- {book['title']}")

print("--- 3. Вся информация о студенте  ---")
query = """
SELECT
students.name,
students.second_name,
groups.title AS group_title,
books.title AS book_title,
subjects.title AS subject_title,
lessons.title AS lesson_title,
marks.value AS mark_value
FROM students
LEFT JOIN `groups` ON groups.id = students.group_id
LEFT JOIN books ON books.taken_by_student_id = students.id
LEFT JOIN marks ON marks.student_id = students.id
LEFT JOIN lessons ON lessons.id = marks.lesson_id
LEFT JOIN subjects ON subjects.id = lessons.subject_id
WHERE students.id = %s
"""
cursor.execute(query, [student_id])
full_info = cursor.fetchall()
if full_info:
    print(f"Студент: {full_info[0]['name']} {full_info[0]['second_name']}")
    print(f"Группа: {full_info[0]['group_title']}")
unique_books = set()
unique_marks = set()

for row in full_info:
    if row['book_title']:
        unique_books.add(row['book_title'])
    if row['subject_title']:
        mark_tuple = (row['subject_title'], row['lesson_title'], row['mark_value'])
        unique_marks.add(mark_tuple)

print("Книги:")
for book in unique_books:
    print(f" - {book}")

print("Данные по учебе:")
for subject, lesson, mark in unique_marks:
    print(f" - Предмет: {subject} | Занятие: {lesson} | Оценка: {mark}")

cursor.close()
db.close()
