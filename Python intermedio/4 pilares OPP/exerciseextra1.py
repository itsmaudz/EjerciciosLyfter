
class Employee:
    def __init__(self, name, salary):
        self._name = name
        self._salary = salary

    @property
    def name(self):
        return self._name

    @property
    def salary(self):
        return self._salary

    @salary.setter
    def salary(self, new_salary):
        if new_salary < 0:
            raise ValueError("Salary cannot be negative")
        self._salary = new_salary

    def promote(self, percentage):
        self.salary = self.salary * (1 + percentage)


def main():
    employee = Employee("Ana", 1000)

    employee.promote(0.1)

    print(employee.name)
    print(employee.salary)


if __name__ == "__main__":
    main()
