# n=int(input("Enter the number of rows : "))
# for i in range(n):
#     sp=i;str=""
#     while sp<n:
#         str+=" "
#         sp+=1
#     for j in range(0,2*i+1):
#         str+="*"
#     print(str)
'''this was the way you used to do'''

'''now learn new approach'''
n=int(input("Enter the number of rows : "))
for i in range(1,n+1):
    print(" "*(n-i),end="")
    print("*"*(2*i-1),end="")
    print("")