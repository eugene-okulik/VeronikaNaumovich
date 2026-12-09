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
cursor.execute(query, ('пи-999', datetime.date(2027,2,1), datetime.date(2027,10,1)))
group_id = cursor.lastrowid
query = "UPDATE students SET group_id = %s WHERE id = %s"
cursor.execute(query, (group_id, student_id))

query = "INSERT INTO subjects (title) VALUES (%s)"
cursor.execute(query, ('Базы данных',))
subject_id_1 = cursor.lastrowid
cursor.execute(query, ('Программирование',))
subject_id_2 = cursor.lastrowid

query = "INSERT INTO lessons (title, subject_id) VALUES (%s, %s)"
cursor.execute(query, ('Введение в SQL', subject_id_1))
lesson_id_1 = cursor.lastrowid
cursor.execute(query, ('JOIN', subject_id_1))
lesson_id_2 = cursor.lastrowid
cursor.execute(query, ('Основы Python', subject_id_2))
lesson_id_3 = cursor.lastrowid
cursor.execute(query, ('Функции', subject_id_2))
lesson_id_4 = cursor.lastrowid

all_lessons = [lesson_id_1, lesson_id_2, lesson_id_3, lesson_id_4]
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
    print(f"Студент: {student['name']} "
          f"| Предмет: {student['subject']} | Занятие: {student['lesson']} | Оценка: {student['value']}")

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
