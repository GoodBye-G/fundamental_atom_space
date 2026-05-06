class Student:
    def __init__(self, name, grade):
        self.name = name
        self.grade = grade

    def get_status(self):
        if self.grade >= 60:
            return "pass"
        else:
            return "fail"

class StudentManager:
    def __init__(self):
        self.students = []

    def add_student(self, name, grade):
        self.students.append(Student(name, grade))

    def display_list(self):
        print("\n--- Список студентів ---")
        for i in range(len(self.students)):
            s = self.students[i]
            print(f"{i + 1}. {s.name} | Оцінка: {s.grade} | Статус: {s.get_status()}")

    def show_statistics(self):
        if not self.students:
            print("Список порожній.")
            return
        total_grade = 0
        for student in self.students:
            total_grade += student.grade
        
        average = total_grade / len(self.students)
        print(f"\nСтатистика: Середній бал — {average:.2f}")

def main():
    manager = StudentManager()
    while True:
        print("\nМеню:")
        print("1. Додати студента")
        print("2. Вивести список")
        print("3. Показати статистику")
        print("4. Вихід")
        
        choice = input("Оберіть дію: ")

        if choice == '1':
            name = input("Введіть ім'я: ")
            try:
                grade = float(input("Введіть оцінку: "))
                manager.add_student(name, grade)
            except ValueError:
                print("Помилка: оцінка має бути числом!")
        elif choice == '2':
            manager.display_list()
        elif choice == '3':
            manager.show_statistics()
        elif choice == '4':
            print("Завершення роботи...")
            break
        else:
            print("Невірний вибір, спробуйте ще раз.")
        if choice == '4':
            break

if __name__ == "__main__":
    main()