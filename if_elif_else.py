#taking A as integer
A=int(input("A :"))
#taking B as string
G=(input("M/F :"))  
#if_elif_else structure

if((A==1 or A==2) and G=="M"):
    print("fee is 100")
elif(A==3 or A==4 or G=="F"):
    print("fee is 200")
elif(A==5 and G=="M"):
    print("fee is 500")
else:
    print("no fee")
