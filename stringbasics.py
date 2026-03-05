#1. ways to define a string
str1='aditya'
str2="adish"
str3="""aditya"""
str4="This is a tutorial\nby me" #newline escape sequence \n
print(str4)
str5="This is a tutorial\tby me" #tab escape sequence \t
print(str5)

#2. how to perform concatenation of two strings
concatstr=str1+str2
print(concatstr)
print(len(concatstr))

#3. how to access/take out a particular character at a specific index in string
ch=str1[0]
print(ch)
print(str1[1])

#4. Remember: Strings are immutable. You can access a character from the string.
#   If a string is defined, you cannot change it.


#5. Slicing/substring/accessing parts of a string/lists
'''str[starting_idx : ending_idx] #ending idx is not included
str="ApnaCollege"
str[1:4] is "pna"
str[:4] is same as str[1:4]
str[1:] is same as str[1:len(str)]
'''
str="ApnaCollege"
print(str[1:4])
print(str[:4])
print(str[4:])
'''Negative index can also be done in slicing 
This is basically backcounting
A   p  p  l  e
-5 -4 -3 -2 -1
str="Apple"
str[-3:-1] is "pl
'''