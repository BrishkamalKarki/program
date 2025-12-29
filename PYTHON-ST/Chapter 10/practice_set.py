# Create a class “Programmer” for storing information of few programmers working at Microsoft.

'''class programmer:

     def __init__(self):

        print("Enter the number of the employee.")
        num: int=int(input(""))
        lst_emp: list=[]

        for i in range(1,num+1):
            name: str=input("Enter the name:")
            language: str=input("Enter the proficient language:")
            address: str=input("Enter the address:")
            age: int=input("Enter the age:")
            print()

            lst_i=[]
            lst_i.append(name)
            lst_i.append(language)
            lst_i.append(address)
            lst_i.append(age)
            lst_emp.append(lst_i)


        for j in range(0,num):
            print()
            print(f"This is the information of worker no. {j+1}\n")
            print(f"Name: {lst_emp[j][0]}")
            print(f"Language: {lst_emp[j][1]}")
            print(f"Address: {lst_emp[j][2]}")
            print(f"Age: {lst_emp[j][3]}")
            print()
        print("Thanks!")
        print()



info = programmer()


        
         '''


# Write a class “Calculator” capable of finding square, cube and square root of a number.

'''class Calculator:
    num=int(input("Enter the number:"))

    def calc(self):

        print("The square is",self.num*self.num)
        print("The square is",self.num**1/2)





scs = Calculator()

scs.calc()'''

# Write a Class ‘Train’ which has methods to book a ticket, get status (no of seats)
# and get fare information of train running under Indian Railways

'''

class train:
    print()
    tic: str=input("Do you want to book the ticket(Y/N)?")
    if ('Y' in tic):
        name: str=input("\nEnter your name:")

        import random
        av_seat=random.randint(0,200)

        booked_seat=200-av_seat

        ur_seat_no=booked_seat+1
    
    else:
        av_seat=999
        
    
inf = train()

if (inf.av_seat==0):
    print("Oops! Looks like no seat is available.")

elif (inf.av_seat==999):
    print()

else:
    print("\n Name:",inf.name)
    print("No of available seats:",inf.booked_seat)
    print("Your seat number:",inf.ur_seat_no,"\n")

                              

'''

# Can you change the self-parameter inside a class to something else (say
# “harry”). Try changing self to “slf” or “harry” and see the effects.

class Tom:
    name="Karna"

    def tom_jerry(abc):
        print(abc.name)

Jerry = Tom()
Jerry.tom_jerry()








