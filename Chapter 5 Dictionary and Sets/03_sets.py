s={1,5,32}  # this is a set
# both set and dictionary are created usuing curly braces

e=set()  # this creates an empty set
# don't write e={} as this means empty dictionary
print(type(s),type(e))

s={1,5,32,5,5,5}
#now in set, each different element will always be present only once
print(s)  #output {32,1,5} 
#order of element is not maintainedd in sets. For order, use lists
#sets are mutable