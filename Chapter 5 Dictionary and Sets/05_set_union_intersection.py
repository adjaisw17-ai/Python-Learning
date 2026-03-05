s1={1,45,6,78}
s2={7,8,1,78}

print(s1.union(s2))
print(s1.intersection(s2))
print(s1-s2)

#how to convert list into set
list=[1,4,4,3,5,6,5,5,7]
s=set(list)
print(s,type(s))