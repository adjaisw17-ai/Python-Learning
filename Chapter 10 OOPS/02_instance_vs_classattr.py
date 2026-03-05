class Employee:
    language="Python" # This is a class attribute
    salary=1200000  # This is a class attribute


obj=Employee()    
obj.language="Javascript"  # This is an instance attribute
print(obj.language,obj.salary)

# Instance attributes take preference over class attributes during assignment & retrieval