

try:
    
    num=int(input('Enter the number:'))
    print(num/0)

    um=int(input('Enter the number:'))
    


# except ZeroDivisionError as m:
#     print(m)

# except ValueError as t:
#     print("Heyyyyyyy")
#     print(t)

# except Exception as t:
#     print("PIka PIka PPIkachu")
#     print(t)


except :
    print("Error!")

# RAISING THE ERROR

num1=int(input("Enter the number:"))
num2=int(input("Enter the number:"))

if (num2==0):
    raise ZeroDivisionError ("This gives the undefined value.")
else:
    print(num1/num2)
