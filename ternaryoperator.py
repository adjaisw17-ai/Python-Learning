#syntax of ternary operator
#  <var>=<val1>if<condition>else<val2>

#example 1
food=input("food : ")
eat="Yes" if food=="cake" else "No"
print(eat)

#other way to directly print the desired result
#example 2
print("sweet") if food=="cake" or food =="jalebi" else print("not sweet")
#you can use logical operators(or/and/..) in condition of ternary operator

#now other way to assign value to a variable using ternary operator
#example 3
age=int(input("age : "))
vote=("yes","no")[age>=18] #if age>=18 then vote="yes", otherwise vote="no"
print(vote)

#example 4
sal=float(input("salary : "))
tax=sal*(0.1,0.2) [sal<=50000]
print(tax)