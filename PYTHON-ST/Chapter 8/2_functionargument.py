
def intro(name,age):
    print(f"His name is {name}.")
    print(f"His age is {age}.")
    return "He is very good person and handsome looking person."
    
inf=intro( "Brishkamal Karki",17)

print(inf)

print("Thanks for your service.")


def avg(n1,n2,n3):
    average=(n1+n2+n3)/3
    return average
ans= avg(3,4,5)

print(ans)


# This is default parameter value.
 
def name(nm= "Karna Raj Karki"):
    print(nm)
name()
# name(input("Enter the name:"))