class Employee:
    language="Python" 
    salary=1200000 
    
    def getInfo(self):
        print(f"The language is {self.language}. The salary is {self.salary}")

    @staticmethod   # this does not require any object
    def greet():    # So this does not require self keyword
        print("Good morning")
obj=Employee()    

obj.getInfo()  # this is similar to Employee.getInfo(obj)
obj.greet()

# Sometimes we need a function that does not use the self-parameter.
# So we define a static method like this