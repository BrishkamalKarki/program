set_1= {2,3,5,6,2,2}

s=set() # this is an empty set
print(type(s))

#in the set no elements are repeated

print(set_1)

'''These are the operators on the set'''

print(len(set_1))

set_1.remove(2)
print(set_1)


set_2={4,5,10}
print(set_1.union(set_2))

print(set_1.intersection(set_2))

set_1.clear()
print(set_1)