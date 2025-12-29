# To find the reminder

a= int(input("Write a number which is to be divided:"))
b= int(input("Write a number that divides the given number:"))
c=float(a%b)
print("The reminder is:", c)

# To check the type of variable assigned using the input function

a=(" Hello")
b=9
print("a is:", type(a))
print("b is:", type(b))

# To check that the given number a is greater than given number b or not

a=int(input("enter a number a:"))
b=int(input("enter a number b"))
c_check=a>b
print("a>b is:", c_check, " and b>a is:", not(c_check))

# To find the average of the of the 2 numbers entered by the user

num1=int(input("Enter the number: "))
num2=int(input("Enter the numeber: "))
sum=num1+num2
print(" The average is ", (sum/2))

# To find the square of the number entered by the user 

number=int(input(" Enter the nummber: "))
print("The square of the entered number is ", number*number)
