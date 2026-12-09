INSERT INTO `students` (name, second_name) VALUES ('Игорь', 'Игнатьев')
INSERT INTO books (title, taken_by_student_id) values ('SGL для профессионалов', 100036)
INSERT INTO books (title, taken_by_student_id) values ('Базы данных. Проектирование.', 100036)
INSERT INTO `groups` (id, title, start_date, end_date) values (25230, 'пи-999', 'oct 2027', 'feb 2027')
UPDATE `students` SET group_id = 25230 WHERE id = 100036
INSERT INTO subjects (title) values ('Базы данных')
INSERT INTO subjects (title) values ('Программирование')
INSERT INTO lessons (title, subject_id) values ('Введение в SQL', 23958)
INSERT INTO lessons (title, subject_id) values ('JOIN', 23958)
INSERT INTO lessons (title, subject_id) values ('Основы Python', 23959)
INSERT INTO lessons (title, subject_id) values ('Функции', 23959)
INSERT INTO marks (value, lesson_id, student_id) values (5, 77676, 100036)
INSERT INTO marks (value, lesson_id, student_id) values (5, 77677, 100036)
INSERT INTO marks (value, lesson_id, student_id) values (5, 77678, 100036)
INSERT INTO marks (value, lesson_id, student_id) values (5, 77679, 100036)

SELECT
    marks.id,
    students.name,
    students.second_name,
    subjects.title,
    lessons.title,
    marks.value
FROM marks
JOIN students ON students.id = marks.student_id
JOIN lessons ON lessons.id = marks.lesson_id
JOIN subjects ON subjects.id = lessons.subject_id
WHERE students.id = 100036;

SELECT
   b.id,
   b.title
FROM books b
where b.taken_by_student_id = 100036;

SELECT
    students.id,
    students.name,
    students.second_name,
    groups.title,
    books.title,
    subjects.title,
    lessons.title,
    marks.value
FROM students
LEFT JOIN `groups` ON groups.id = students.group_id
LEFT JOIN books ON books.taken_by_student_id = students.id
LEFT JOIN marks ON marks.student_id = students.id
LEFT JOIN lessons ON lessons.id = marks.lesson_id
LEFT JOIN subjects ON subjects.id = lessons.subject_id
WHERE students.id = 100036;

