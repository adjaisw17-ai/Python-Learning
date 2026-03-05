marks={
    "Harry":100,
    "Shubham":56,"Rohan":23,
    0: "shrey"
}
print(marks)

print(marks.items())
print(marks.keys()) #gives the dictionary key names
print(marks.values()) #gives the values corresponding to dict keys
marks.update({"Harry":99}) #updates the value corresponding to "harry"
print(marks) #this shows that dictionary is mutable
marks.update({"Harry":97,"Renuka":100}) #now "Renuka" is added at the end of the dictionary
print(marks)


print(marks.get("Harry")) #output 100
'''Now let's understand the difference b/w marks.get() and marks["key name"]'''
print(marks.get("Harry2"))  #output None
print(marks["Harry2"])  #gives an error