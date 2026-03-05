#if the values are same even if data types are different
# then the set considers them as only one
print(1==1.0) #True
s=set()
s.add(20)
s.add(20.0)
s.add("20")
print(s)
print(len(s))