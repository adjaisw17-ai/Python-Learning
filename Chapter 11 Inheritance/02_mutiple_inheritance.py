class Employee:
    name="Aditya"
    def show(self):
        print(f"The name of the employee is {self.name}")

class Code:
    language="Python"
    def printLanguages(self):
        print(f"Out of all the languages here is your language {self.language}")
    
class Programmer(Employee,Code):   # Inheritance
    language="English"
    def showLanguage(self):
        print(f"The name is {self.name} and he is good with {self.language} language")


b=Programmer()
b.show()  
b.printLanguages()    # here, since self.language="English" already exists, so the default language="Python" of Code is negleccted
b.showLanguage()