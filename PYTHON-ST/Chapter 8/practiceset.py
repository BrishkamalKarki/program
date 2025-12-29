# Write a program using functions to find greatest of three numbers.

'''def large(a,b,c):
    if(a>b and a>c):
        return a
    elif(b>a and b>c ):
        return b
    else:
        return c


print(f"The greatest among the numberes  is {large(int(input("Enter the number:")),
int(input("Enter the number:")),
int(input("Enter the number:")))}")
'''

# Write a python program using function to convert Celsius to Fahrenheit.

'''def ctof(celcius):
    return (celcius*1.8)+32


value=input("Enter the vlaue in degree celcius to convert it into the fahrenhite.")
print(f"The fahrenhite scale value of {value} deg C is {ctof(int(value))} deg F.")
'''

# How do you prevent a python print() function to print a new line at the end.

'''def prnt():
    print("I love you",end=' ')
    print("Karna Raj Karki")

prnt()
'''


# Write a recursive function to calculate the sum of first n natural numbers.

'''def sum(n):
    if n==0:
        return 0
    else:
        return n+sum(n-1)

num=int(input("Enter the natural number:"))
print(f"The sum of {num} natural number is {sum(num)}.")
'''

#  Write a python function to print first n lines of the following pattern:
# ***
# ** - for n = 3
# *


'''def pattern(n):

    for i in reversed( range(1,1+n)):
        print("*"*(i))



num=int(input("Enter the number:"))
pattern(num)
'''

# Write a python function to remove a given word from a list ad strip it at the same
# time.

def lisst(lst):
    list.remove("Ram")
    print(list)
    list.insert(0,"Ram")
    print(list)




list=["Ram",19,"Kathmandu"]
lisst(list)
    








