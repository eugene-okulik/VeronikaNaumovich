import os
import datetime

base_path = os.path.dirname(__file__)
homework_path = os.path.dirname(os.path.dirname(base_path))
file_path = os.path.join(homework_path, 'eugene_okulik', 'hw_13', 'data.txt')
print(file_path)

with open(file_path, encoding='utf-8') as file:
    for line in file:
        line = line.strip()
        if not line:
            continue

        parts = line.split(' - ')
        left_part = parts[0]
        right_part = parts[1]
        right_part_lower = right_part.lower()
        date_time_str = left_part.split(' ', 1)[1]

        date_obj = datetime.datetime.strptime(date_time_str, '%Y-%m-%d %H:%M:%S.%f')

        if "на неделю позже" in right_part_lower:
            new_date = date_obj + datetime.timedelta(weeks=1)
            print(new_date)

        elif "день недели" in right_part_lower:
            days_of_week = ["Понедельник", "Вторник", "Среда", "Четверг", "Пятница", "Суббота", "Воскресенье"]
            day_number = date_obj.weekday()
            day_name = days_of_week[day_number]
            print(day_name)

        elif "сколько дней назад" in right_part_lower:
                            now = datetime.datetime.now()
                            difference = now - date_obj
                            print(difference.days)
