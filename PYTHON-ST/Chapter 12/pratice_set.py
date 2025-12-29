#  Write a program to open three files 1.txt, 2.txt and 3.txt if any these files are not 
#  present, a message without exiting the program must be printed prompting the same.



'''def filesan():

    try:

        with open ('1.txt') as f1:
            f1.read()
        with open ('1.txt') as f2:
            f2.read()
        with open ('1.txt') as f3:
            f3.read()
    
        print("Files already exists.")
    
    except:

        print("No such files are present.")

filesan()'''


#  Write a program to print third, fifth and seventh element from a list using enumerate 
#  function.

'''listaa: list[int,str]=[23,99999,"Rametank","Dhaka",4,45,"arr",34]

for index, item in enumerate(listaa):
    if (index==2):
        print(item)
    if (index==4):
        print(item)
    if (index==6):
        print(item)'''

#  Write a list comprehension to print a list which contains the multiplication table of a 
#  user entered number

'''print("\nEnter the number:")
num: int=int(input())
in_list_for_multiplication: list[int]=[1,2,3,4,5,6,7,8,9,10]
in_list_for_multiplication: list[int]=[ numbers*num for numbers in in_list_for_multiplication]
print(in_list_for_multiplication)'''

#  Write a program to display a/b where a and b are integers. If b=0, display infinite by 
#  handling the ‘ZeroDivisionError’.

'''num_1: int=int(input("Enter the number:"))
num_2: int=int(input("Enter the number:"))

try:

    print("The division is:",num_1/num_2)

except ZeroDivisionError:
    print("Mathematical Error...")'''
    

# Store the multiplication tables generated in problem 3 in a file named Tables.txt.


with open ("multiplicationtable.txt","a") as filemul:
    print("\nEnter the number:")
    num: int=int(input())
    
    in_list_for_multiplication: list[int]=[ numbers*num for numbers in range(1,11)]
    print(in_list_for_multiplication)
    filemul.write("\n")
    for i, item in enumerate(in_list_for_multiplication):
        filemul.write(f"{num}*{i+1}={item}\n")
    print(f"The multiplication table of {num} is written in file.")












