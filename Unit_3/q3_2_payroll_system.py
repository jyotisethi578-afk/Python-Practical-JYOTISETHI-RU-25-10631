# Name: JYOTI SETHI | Roll No: RU-25-10631| Unit: 3 | Question: 3.2
# University Employee & Payroll System (Inheritance, Overriding, Polymorphism)


class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return f"{self.emp_id:<6}{self.name:<12}{self.department:<12}"


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra_pct, da_pct, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra_pct, self.da_pct, self.bonus = hra_pct, da_pct, bonus

    def calculate_salary(self):
        return self.base_salary * (1 + (self.hra_pct + self.da_pct) / 100) + self.bonus

    def display_info(self):
        return super().display_info() + "Full-Time "


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate, self.hours_worked = hourly_rate, hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

    def display_info(self):
        return super().display_info() + "Part-Time "


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_pct):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_pct = attendance_pct

    def calculate_salary(self):
        return self.base_salary * (self.attendance_pct / 100)

    def display_info(self):
        return super().display_info() + "Intern    "


staff = [
    FullTimeEmployee(101, "Dr. Sharma", "CSE", 60000, 20, 30, 5000),
    FullTimeEmployee(102, "Prof. Verma", "Maths", 55000, 20, 30, 4000),
    PartTimeEmployee(201, "Anita", "Physics", 500, 80),
    PartTimeEmployee(202, "Rohit", "English", 450, 60),
    Intern(301, "Kiran", "CSE", 10000, 90),
    Intern(302, "Neha", "Library", 8000, 75),
]

print("=" * 60)
print("        MONTHLY PAYROLL REPORT")
print("=" * 60)
print(f"{'ID':<6}{'Name':<12}{'Dept':<12}{'Type':<10}{'Salary':>12}")
print("-" * 60)
total = 0
for emp in staff:                                   # polymorphism
    sal = emp.calculate_salary()
    total += sal
    print(f"{emp.display_info()}{sal:>12,.2f}")
print("-" * 60)
print(f"{'TOTAL EXPENDITURE':<40}{total:>12,.2f}")
