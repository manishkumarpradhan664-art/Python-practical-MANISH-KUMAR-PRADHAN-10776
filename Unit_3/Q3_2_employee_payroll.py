# Name: MANISH KUMAR PRADHAN | Roll No: RU-25-10776 | Unit: 3 | Question: 3.2
"""University Employee & Payroll System demonstrating inheritance and polymorphism."""

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = float(base_salary)

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print(f"{self.emp_id} | {self.name} | {self.department} | "
              f"{type(self).__name__} | Monthly salary: Rs. {self.calculate_salary():,.2f}")

class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra, self.da, self.bonus = map(float, (hra, da, bonus))

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus

class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate, self.hours_worked = float(hourly_rate), float(hours_worked)

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_factor):
        super().__init__(emp_id, name, department, 0)
        self.stipend, self.attendance_factor = float(stipend), float(attendance_factor)

    def calculate_salary(self):
        return self.stipend * self.attendance_factor

employees = [
    FullTimeEmployee("E101", "Asha", "IT", 30000, 8000, 4000, 2000),
    PartTimeEmployee("E102", "Ravi", "Support", 500, 40),
    Intern("E103", "Neha", "HR", 10000, 0.90),
]

print("--- MONTHLY PAYROLL REPORT ---")
total = 0
for employee in employees:  # polymorphic method call
    employee.display_info()
    total += employee.calculate_salary()
print(f"\nTotal monthly expenditure: Rs. {total:,.2f}")
