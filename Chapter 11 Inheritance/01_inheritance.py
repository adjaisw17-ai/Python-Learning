class Employee:
    name="Aditya"
    def show(self):
        print(f"The name of the employee is {self.name}")
    
class Programmer(Employee):   # Inheritance
    language="English"
    def showLanguage(self):
        print(f"The name is {self.name} and he is good with {self.language} language")


b=Programmer()
b.show()  # We can use the function of the base class from the derived class
b.showLanguage()
