# Write a program to find the greatest of four numbers entered by the user. 

'''print()

a=int(input("Enter the number:"))
b=int(input("Enter the number:"))
c=int(input("Enter the number:"))
d=int(input("Enter the number:"))

print()

if(a>b and a>c and a>d):
    print(a,"is greater.")
elif(b>a and b>c and b>d):
        print(b,"is greater.")
elif(c>a and c>b and c>d):
          print(c,"is greater.")
else:
           print(b,"is greater.")


print()'''

"""Write a program to find out whether a student has passed or failed if it requires a 
   total of 40% and at least 33% in each subject to pass. Assume 3 subjects and 
   take marks as an input from the user"""

'''print()

name=input("Enter the name:").capitalize()

print()

m1=int(input("Enter the marks in computer:"))
m2=int(input("Enter the marks in physics:"))
m3=int(input("Enter the marks in maths:"))

sum=m1+m2+m3

per=(sum/180)*100

if( per>40 and m1>33 and m2>33 and m3>33 ):
        print("Dear",name,"You have passed the exam with",per,"%. Congrats!")
else:
                print("Dear",name,"You have failed the exam. Try again next year!")'''

'''A spam comment is defined as a text containing following keywords: 
“Make a lot of money”, “buy now”, “subscribe this”, “click this”. Write a program 
to detect these spams.'''

'''print()

a="make a lot of money".capitalize()
b="buy now".capitalize()
c="subscribe this".capitalize()

commt=input("Enter your comment:").capitalize()

if(a in commt or b in commt or c in commt):
    print("Scam Alert!")
else:
    print("You are safe to proceed.")'''


# Write a program to find whether a given username contains less than 10 characters or not

'''print()

username=input("Enter the username:")
length=int(len(username)) 

if(length<10):
    print("less than 10")
else:
    print("more than or equall to 10")''' 


# Write a program which finds out whether a given name is present in a list or not

'''list={"ram", "shyam", "hari", "gopal"}
print(list)

print()

name=input("Enter the name: ")

print()

if(name in list ):
    print("The name is present in the list")
else:
        print("The name is not present in the list")'''


'''Write a program to calculate the grade of a student from his marks from the 
following scheme: 
90 - 100 => Ex 
80 - 90 => A 
70 - 80 => B 
60 - 70  =>C 
50 - 60 => D 
<50     => F'''

'''print()

marks=input("Enter the marks in a subject:")
marks=int(marks)

print()

if(marks>=90 and marks<=100 ):
    print("You obtained A")
elif(marks>=80 and marks<=90 ):
    print("You obtained B")
else:
    print("You failed")'''

# Write a program to find out whether a given post is talking about “Harry” or not. 


post="the oj among them are Ram, Shyam, Karna, Daya, Brishkamal"

if ('Brishkamal' in post):
    print(" Yes, there is name Brishkamal in the post")
else:
    print(" No, there is not name Brishkamal in the post")


