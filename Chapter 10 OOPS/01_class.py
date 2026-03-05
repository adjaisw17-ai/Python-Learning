class Employee:
    language="Py" # This is a class attribute
    salary=1200000  # This is a class attribute


obj=Employee()    # Creating an object of class Employee
obj.name="Harry"  # This is a class attribute
print(obj.name,obj.language,obj.salary)

rohan=Employee()  # Creating another object of class Employee
rohan.name="Rohan Roro Robinson"
print(rohan.name,rohan.salary,rohan.language)


# Here name is object attribute and salary and language are attributes as they directly belong to the class