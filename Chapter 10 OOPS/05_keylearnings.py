class Demo:
    a=4

o=Demo()
print(o.a)  # Prints the class attribute because instance attribute is not present 
# 4

o.a=0  # Instance attribute is set
print(o.a)   # Prints instance attribute because instance attribute is present
# 0

print(Demo.a)  # 4

# This shows that instance attribute cannot change class attribute