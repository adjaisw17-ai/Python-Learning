'''str="I am a coder"
str.endswith("er")  #returns true if string ends with the given substring("er")
str.captialize()  #capitalizes 1st char and converts all other char in lowerCase
str.replace(old,new)  #replaces all occurences of old substring/character with new one(not case sensitive)
str.find(word)  #returns 1st index of 1st occuerrence(if the given substring is not present in the string, then -1 is returned)
str.count("am")  #counts the occurrence of the given substring(not case sensitive)

For some other functions...read code with harry python handbook
'''

str="i am studying python from ApnaCollege"
print(str.endswith("ege"))
print(str.capitalize())
#but this causes no change in the original string as the strings are immutable
#to change the original string .... do this
print(str)
str=str.capitalize()
print(str)

print(str.replace("python","java"))
print(str.replace("a","o"))##this is not case sensitive(a and A are same for it)

print(str.find("am"))
#if the given substring is not present in the string, then -1 is returned
print(str.find("Q"))

print(str.count("a"))