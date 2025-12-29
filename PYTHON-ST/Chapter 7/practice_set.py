# Write a program to print multiplication table of a given number using for loop. 

'''num=int(input("Enter the number of which you want the multiplication table."))

for i in range(1,11):
    m=num*i
    print(f"{num}*{i}={m}")
'''

# Write a program to greet all the person names stored in a list ‘l’ and which starts with S. 

'''li=st= ["Harry", "Soham", "Sachin", "Rahul", 'Sakaar']

for i in list:
    c=i.startswith("S")
    if (c ):
        print("Namaste!",i)

'''

# Attempt problem 1 using while loop.

'''num=int(input("Enter the number of which you want the multiplication table."))

n=1
while (n<11):
    m=n*num
    print(f"{num}*{n}={m}")
    n+=1
'''


# Write a program to find whether a given number is prime or not. 
 
'''num=int(input("Enter the number:"))

cnt=0

for i in range(1,num+1):

    c=num%i
    if (c==0):
        cnt=cnt+1
if (cnt==2):    
    print(f"{num} is prime.")
else:
    print(f"{num} is composite.")

'''

# 5. Write a program to find the sum of first n natural numbers using while loop. 

'''a=int(input('Enter the number:'))

i=1
sum=0
while(i<a+1):
    sum+=i
    i+=1
print(sum)'''


# Write a program to calculate the factorial of a given number using for loop. 

'''number=int(input("Enter the number:"))

fac=1
for i in range(1,number+1):
    fac*=i

print(f"The factorial of {number} is {fac}.")

'''

# Write a program to print the following star pattern. 
# * 
# *** 
# ***** for n = 3 
# 8. Write a program to print the following star pattern: 
# * 
# ** 
# ***      for n = 3 
# 9. Write a program to print the following star pattern. 
# * * * 
# *   *   for n = 3 
# * * * 


num=int(input("Enter the number:"))

for i in range(1,num+1):
    print()
    print(" "*(num-i),end="")
    print("*"*(2*i-1))
print()


num=int(input("Enter the number:"))




for i in range(1,num+1):
    print()
    for j in range(1,i+1):
        print("*",end="")
print()



num=int(input("Enter the number:"))

for i in range(1,num+1):
   if (i%2!=0):
       print("***")
   else:
       print("* *")
       
       


    







