n=int(input("Enter the number of elements in list : "))
lst=[]
str=""
for i in range(n):
    x=input("Enter : ")
    lst.append(x)
    str+=x
s=set(lst)
list_count=[]
for item in s:
    count=str.count(item)
    list_count.append((item,count))
list_count.sort(key=lambda x:x[1])

print(f"Maximum frequency is of {(list_count[1])[1]}")
# print(f"Second Maximum frequency is of {(list_count[2])[1]}")
# similarly we can find third maximum.....