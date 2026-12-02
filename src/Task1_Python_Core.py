
import csv


# Function with *args and **kwargs

def bonus(salary, rate=0.1, *extras, **options):

    result = salary * rate

    for i in extras:
        result = result + i

    if "cap" in options:
        if result > options["cap"]:
            result = options["cap"]

    return result



# print("Bonus:", bonus(50000, 0.1, 1000, 2000))
# print("Bonus with cap:", bonus(50000, 0.1, 1000, cap=5000))


# OOPS - Inheritance and Exception Handling

class InvalidSalaryError(Exception):
    pass

class Employee:

    def __init__(self, name, salary):
        if salary < 0:
              raise InvalidSalaryError(
                f"Invalid salary: {salary}"
            )
             
        self.name = name
        self.salary = salary

    def annual_salary(self):
        return self.salary * 12

    def get_details(self):
        return f"Name: {self.name},\n Salary: {self.salary}"

class Manager(Employee):

    def __init__(self, name, salary, teamsize):
            
            self.teamsize = teamsize
            super().__init__(name,salary)

    def get_details(self):
            return f"Name: {self.name},\n Salary: {self.salary},\n Team Size: {self.teamsize}"


object1 = Manager("Priya", 60000, 5)
object2 =Employee("Arun",70000)

# print(object1.get_details())
# print(object2.get_details())

try:
    object3 = Employee("Arun", -500)
    object4 = Manager("Priya", 60000, 5)

except InvalidSalaryError as e:
    print("Error:", e)

finally:
    print("Transaction finished")

# List Comphrension

with open("Week1_Assessment/data/employees.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    employees = list(reader)

high_salary_names = []

for emp in employees:
    salary = int(emp["salary"])

    if salary > 50000:
        high_salary_names.append(emp["name"])

print("Above 50000:", high_salary_names)


raised_salaries = list(
    map(lambda emp: int(emp["salary"]) * 1.10, employees)
)

# print("Salaries after 10% raise:", raised_salaries)

chennai_employees = list(
    filter(lambda emp: emp["city"] == "Chennai", employees)
)

chennai_names = [emp["name"] for emp in chennai_employees]

print("Chennai:", chennai_names)

# for loop with continue (skip salary 0) and break (stop after the first salary above 85000)
for i in range(len(employees)):
    emp = employees[i]
    new_salary = raised_salaries[i]

    if new_salary == 0:
        continue

    if new_salary > 85000:
        
        break

    # print("Employee:", emp["name"], "Updated Salary:", new_salary)