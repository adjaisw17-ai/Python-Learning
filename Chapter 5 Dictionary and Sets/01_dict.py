# Syntax of a dictionary
d={}  # empty dictionary
marks={
    "Harry":100,
    "Shubham":56,"Rohan":23,
    0: "shrey"
}
print(marks,type(marks))
# print(marks[0])  Returns an error 
print(marks["Harry"])  #output 100
# print(marks["harry"])  gives an error as "harry" doesn't exists in marks
# this is case sensitve 