class Employee:
    def __init__(self, name, department, salaries):
        self.name = name
        self.department = department
        self.salaries = salaries

employees_list = []
tasks_queue = []

count_emp = int(input("Скільки співробітників додати? "))

for i in range(count_emp):
    name = input(f"Ім'я співробітника №{i+1}: ")
    dept = input("Відділ: ")
    
    months = int(input(f"За скільки місяців ввести зарплату для {name}? "))
    salary_array = []
    for m in range(months):
        s = int(input(f"Зарплата за місяць {m+1}: "))
        salary_array.append(s)
    
    new_emp = Employee(name, dept, salary_array)
    employees_list.append(new_emp)

count_tasks = int(input("\nСкільки задач додати в чергу? "))
for i in range(count_tasks):
    task_name = input(f"Назва задачі №{i+1}: ")
    tasks_queue.append(task_name)

print("\nЗвіт по співробітниках:")
for emp in employees_list:
    avg = sum(emp.salaries) / len(emp.salaries)
    
    if avg > 2000:
        status = "Високий рівень"
    else:
        status = "Стандартний рівень"
        
    print(f"Співробітник: {emp.name} | Відділ: {emp.department} | Сер. зарплата: {avg:.2f} | Статус: {status}")
