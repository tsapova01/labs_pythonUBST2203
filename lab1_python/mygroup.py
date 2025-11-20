groupmates = [
    {
        "name": "Александр",
        "surname": "Иванов",
        "exams": ["Информатика", "ЭЭиС", "Web"],
        "marks": [4, 3, 5]
    },
    {
        "name": "Иван",
        "surname": "Петров",
        "exams": ["История", "АиГ", "КТП"],
        "marks": [4, 4, 4]
    },
    {
        "name": "Кирилл",
        "surname": "Смирнов",
        "exams": ["Философия", "ИС", "КТП"],
        "marks": [5, 5, 5]
    }
]

def print_students(students):
    print("Имя".ljust(15), "Фамилия".ljust(10), "Экзамены".ljust(30), "Оценки".ljust(20))
    for student in students:
        print(student["name"].ljust(15), student["surname"].ljust(10), str(student["exams"]).ljust(30), str(student["marks"]).ljust(20))

def filter_students_by_average_mark(students, min_avg_mark):
    filtered_students = []
    for student in students:
        avg_mark = sum(student["marks"]) / len(student["marks"])
        if avg_mark > min_avg_mark:
            filtered_students.append(student)
    return filtered_students
while True:
    try:
        min_mark = float(input("Введите средний балл: "))
        break
    except ValueError:
        print("Ошибка: введите числовое значение для среднего балла.")

filtered_group = filter_students_by_average_mark(groupmates, min_mark)
if filtered_group:
    print("\nСтуденты с средним баллом выше", min_mark, ":")
    print_students(filtered_group)
else:
    print("Нет студентов с средним баллом выше", min_mark)
