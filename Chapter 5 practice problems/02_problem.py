# list=[]
# for i in range(8):
#     list.append(int(input("Enter the number : ")))
# s=set(list)
# print(s)
'''this was first way '''

'''now new way using method of sets'''
s=set()
for i in range(8):
    s.add(int(input("Enter the number : ")))
print((s))