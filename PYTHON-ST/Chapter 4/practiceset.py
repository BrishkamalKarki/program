# Write a program to store seven fruits in a list entered by the user

a=input("Enter the 1st fruit: ")
b=input("Enter the 2nd fruit: ")
c=input("Enter the 3rd fruit: ")

list=[a,b,c]
print(list)

c,d,e= list
print(c,d,e)

# Write a program to accept marks of 6 students and display them in a sorted manner

st_1=int(input("marks: "))
st_2=int(input("marks: "))
st_3=int(input("marks: "))
mark_tupple=(st_1,st_2,st_3)
sorted(mark_tupple)
a,b,c=mark_tupple
print(f"The marks of the 3 students in the computer are: ", a,b,c)

# Check that a tuple type cannot be changed in python

# tuple_2=('karna',17,'pulchowk','single')
# print(type(tuple_2))



# Write a program to sum a list with 4 numbers

list=[4,4,4,4]
print(sum(list))

# Write a program to sum a list with 4 numbers

a = (7, 0, 8, 0, 0, 9) 
print(a.count(0))

