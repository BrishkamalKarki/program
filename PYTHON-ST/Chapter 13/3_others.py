
# JOIN METHODS (STRINGS)

lis2t=["HarryTheCoder","is","a","Donkey","no.","1"]
new_list=" ".join(lis2t)
print(new_list)

# FORMAT METHOD (STRINGS)

sentence = "I {1} is {0}.".format("Brishkamal Karki","dangerous person")
sentence = "I {} is {}.".format("Brishkamal Karki","dangerous person")
print(sentence)

# MAP METHOD

lis=[1,2,3,4,5,6,7,8,9,10]

cube=lambda n:n*n*n
cubed_list=list(map(cube,lis))
print(type(cubed_list))
print((cubed_list))

# RETURN METHOD

def prime(lis):
    for i in range(2,lis):
        if (lis%i==0):
            return False
        return True
prime_list=list(filter(prime, lis))
print(prime_list)

# REDUCE METHOD

from functools import reduce 
def mul_mul(n,p):
    return n*p

multiply=reduce(mul_mul,lis)
print(multiply)

# 
    