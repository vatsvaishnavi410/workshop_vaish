class employee:
    def __init__(self,id,name,department,salary):
        self.id=id
        self.name=name
        self.department=department
        self.salary=salary
    def display(self):
        print("Employee ID:",self.id)
        print("Employee Name:",self.name)
        print("Employee Department:",self.department)
        print("Employee Salary:",self.salary)
        def get_salary(self):
            