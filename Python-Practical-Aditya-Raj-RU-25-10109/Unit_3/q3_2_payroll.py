# Name: Aditya Raj | Roll No: RU-25-10109 | Unit: 3 | Question: 3.2
# University Employee & Payroll System (Inheritance & Polymorphism)


class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return (f"{self.emp_id:<6}{self.name:<14}{self.department:<12}"
                f"{type(self).__name__:<20}")


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra_pct=20, da_pct=10, bonus=0):
        super().__init__(emp_id, name, department, base_salary)
        self.hra_pct, self.da_pct, self.bonus = hra_pct, da_pct, bonus

    def calculate_salary(self):
        hra = self.base_salary * self.hra_pct / 100
        da = self.base_salary * self.da_pct / 100
        return self.base_salary + hra + da + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate, self.hours_worked = hourly_rate, hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, days_present, working_days=26):
        super().__init__(emp_id, name, department, stipend)
        self.days_present, self.working_days = days_present, working_days

    def calculate_salary(self):
        return self.base_salary * (self.days_present / self.working_days)   # attendance factor


def payroll_report(staff):
    print("\n" + "=" * 68)
    print(f"{'ID':<6}{'Name':<14}{'Dept':<12}{'Type':<20}{'Salary (Rs.)':>14}")
    print("=" * 68)
    total = 0
    for emp in staff:                         # polymorphic call
        pay = emp.calculate_salary()
        total += pay
        print(emp.display_info() + f"{pay:>14,.2f}")
    print("-" * 68)
    print(f"{'TOTAL MONTHLY EXPENDITURE':<52}{total:>14,.2f}")


def main():
    staff = [
        FullTimeEmployee("E101", "Dr. Sharma", "CS", 80000, 20, 10, 5000),
        FullTimeEmployee("E102", "Prof. Rao", "Maths", 70000, 20, 10, 3000),
        PartTimeEmployee("E201", "Anita Verma", "Physics", 800, 60),
        PartTimeEmployee("E202", "Rahul Jain", "CS", 900, 45),
        Intern("I301", "Neha Singh", "CS", 12000, 22),
        Intern("I302", "Aman Gupta", "Library", 10000, 26),
    ]
    payroll_report(staff)


if __name__ == "__main__":
    main()
