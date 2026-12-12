import csv
import os

import dotenv
import pymysql as mysql

dotenv.load_dotenv()

base_path = os.path.dirname(__file__)
homework_path = os.path.dirname(os.path.dirname(base_path))
file_path = os.path.join(homework_path, 'eugene_okulik', 'Lesson_16', 'hw_data', 'data.csv')
data_from_csv = []
with open(file_path, newline='') as csv_file:
    file_data = csv.DictReader(csv_file)
    for row in file_data:
        data_from_csv.append(row)

db = mysql.connect(
    user=os.getenv('DB_USER'),
    password=os.getenv('DB_PASSW'),
    host=os.getenv('DB_HOST'),
    port=int(os.getenv('DB_PORT')),
    database=os.getenv('DB_NAME')
)
print("Успешное подключение к БД!")
cursor = db.cursor(mysql.cursors.DictCursor)

query = """
    SELECT 
        students.name, 
        students.second_name, 
        `groups`.title AS group_title, 
        books.title AS book_title, 
        subjects.title AS subject_title, 
        lessons.title AS lesson_title, 
        marks.value AS mark_value
    FROM students
    JOIN `groups` ON students.group_id = groups.id
    JOIN books ON books.taken_by_student_id = students.id
    JOIN marks ON marks.student_id = students.id
    JOIN lessons ON lessons.id = marks.lesson_id
    JOIN subjects ON subjects.id = lessons.subject_id
"""
cursor.execute(query)
db_data = cursor.fetchall()

db_rows_set = set()
for row in db_data:
    db_rows_set.add((
        row['name'], row['second_name'], row['group_title'],
        row['book_title'], row['subject_title'],
        row['lesson_title'], str(row['mark_value'])
    ))

missing_data = []

for csv_row in data_from_csv:
    csv_tuple = (
        csv_row['name'], csv_row['second_name'], csv_row['group_title'],
        csv_row['book_title'], csv_row['subject_title'],
        csv_row['lesson_title'], csv_row['mark_value']
    )
    if csv_tuple not in db_rows_set:
        missing_data.append(csv_row)
if missing_data:
    print("🔍 Следующих данных из файла НЕТ в базе:")
    for row in missing_data:
        print(f" - Студент: {row['name']} {row['second_name']}, "
              f"Группа: {row['group_title']}, Книга: {row['book_title']}, Предмет: {row['subject_title']}, "
              f"Урок: {row['lesson_title']}, Оценка: {row['mark_value']}")
else:
    print("Все данные из CSV файла присутствуют в базе!")
