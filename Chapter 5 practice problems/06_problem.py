language={}  #creating an empty dictionary
for i in range(4):
    name=input("Enter your name : ")
    lang=input("Enter your language : ")
    language.update({name:lang})
print(language)

#if names are same, then the final language will get updated
#but if two different names have same language, then there is no updation or problem
