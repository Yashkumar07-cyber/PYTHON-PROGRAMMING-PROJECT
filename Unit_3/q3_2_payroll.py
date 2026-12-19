# Name: Yash Kumar Kohle
# Roll Number: RU-25-11627
# Unit: 3
# Question: 3.2

"""University Employee & Payroll System (Inheritance + Polymorphism)"""


class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def role(self):
        return "Employee"

    def display_info(self):
        print(f"{self.emp_id:<7}{self.name:<14}{self.department:<12}"
              f"{self.role():<11}{self.calculate_salary():>12,.2f}")


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary,
                 hra_pct=20, da_pct=10, bonus=0):
        super().__init__(emp_id, name, department, base_salary)
        self.hra_pct, self.da_pct, self.bonus = hra_pct, da_pct, bonus

    def calculate_salary(self):
        hra = self.base_salary * self.hra_pct / 100
        da = self.base_salary * self.da_pct / 100
        return self.base_salary + hra + da + self.bonus

    def role(self):
        return "Full-Time"


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate, self.hours_worked = hourly_rate, hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

    def role(self):
        return "Part-Time"


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_pct):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_pct = attendance_pct

    def calculate_salary(self):
        factor = 1.0 if self.attendance_pct >= 90 else self.attendance_pct / 100
        return self.base_salary * factor

    def role(self):
        return "Intern"


def main():
    staff = [
        FullTimeEmployee("E001", "Dr. Sharma", "Physics", 80000, 25, 12, 10000),
        FullTimeEmployee("E002", "Prof. Verma", "Maths", 70000, 20, 10, 5000),
        PartTimeEmployee("E003", "Neha Singh", "English", 800, 60),
        PartTimeEmployee("E004", "Ravi Patel", "Computer", 1000, 45),
        Intern("E005", "Aman Yadav", "Computer", 12000, 95),
        Intern("E006", "Pooja Das", "Chemistry", 12000, 75),
    ]

    print("=" * 64)
    print("             MONTHLY PAYROLL REPORT")
    print("=" * 64)
    print(f"{'ID':<7}{'Name':<14}{'Dept':<12}{'Role':<11}{'Salary':>12}")
    print("-" * 64)
    for emp in staff:                 # polymorphic call
        emp.display_info()
    print("-" * 64)
    total = sum(e.calculate_salary() for e in staff)
    print(f"{'TOTAL EXPENDITURE':<44}{total:>12,.2f}")

    print("\nExpenditure by role:")
    by_role = {}
    for e in staff:
        by_role[e.role()] = by_role.get(e.role(), 0) + e.calculate_salary()
    for role, amt in by_role.items():
        print(f"  {role:<10}: {amt:>12,.2f}")


if __name__ == "__main__":
    main()
