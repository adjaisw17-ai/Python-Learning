# __init__() is a special method which is first run as soon as the object is created
# __init__() is known as constructor
# It takes self-argument and can also take further arguments

class Employee:
    language="Python" 
    salary=1200000 
    
    def __init__(self,name,salary,language):  # Dunder method which is automatically called
        self.name=name
        self.salary=salary
        self.language=language
    
    def getInfo(self):
        print(f"Name is {self.name}.The language is {self.language}. The salary is {self.salary}")

obj=Employee("Harry",130000,"Javascript")    

obj.getInfo() 