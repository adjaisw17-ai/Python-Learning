class Employee:
    language="Python" 
    salary=1200000 
    
    def getInfo(self):
        print(f"The language is {self.language}. The salary is {self.salary}")

obj=Employee()    

obj.getInfo()  # this is similar to 
# Employee.getInfo(obj)

# If we don't write self, then it will give error
# that it is not able to recognize the object

# You can write anythinf=g in placr of 'self'...It will work 