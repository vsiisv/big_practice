def calculate_average(grades):
    if grades != []:
        sum_grades = sum(grades)
        average = sum_grades / len(grades)
        return average
    else:
        return 0


def avg_all_students(students):
    count_of_students = len(students)
    sum_avg = 0
    for student in students:
        sum_avg += calculate_average(student["grades"])
    return sum_avg / count_of_students


def avg_min(students):
    list_of_averages = []
    for student in students:
        list_of_averages.append(calculate_average(student["grades"]))
    return min(list_of_averages)


def remove_min_average_student(students):
    min_average = avg_min(students)
    for student in students:
        if calculate_average(student["grades"]) == min_average:
            students.remove(student)
            break


students = [
    {"name": "Harry", "grades": [80, 90, 78]},
    {"name": "Hermione", "grades": [85, 95, 92]},
    {"name": "Ron", "grades": [70, 75, 80]},
    {"name": "Draco", "grades": [60, 65, 70]},
    {"name": "Luna", "grades": [88, 92, 85]},
    {"name": "Neville", "grades": [75, 80, 78]},
    {"name": "Ginny", "grades": [82, 88, 90]},
    {"name": "Fred", "grades": [90, 85, 88]},
    {"name": "George", "grades": [89, 84, 91]},
    {"name": "Cho", "grades": [68, 52, 40]},
    {"name": "Cedric", "grades": [92, 90, 94]},
    {"name": "Test", "grades": []},
]


for student in students:
    average = calculate_average(student["grades"])

    if average >= 75:
        print(f"""
        Имя: {student["name"]}
        Средний балл: {round(average, 2)}
        Статус: Успешен
       """)


students.append({"name": "Palumna", "grades": [100, 95, 98]})
print(f"Средний балл по всем студентам: {round(avg_all_students(students), 2)}")
remove_min_average_student(students)
print(f"Средний балл по всем студентам: {round(avg_all_students(students), 2)}")
