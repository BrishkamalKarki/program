# prime numbers 

print()

userinput=int(input("Enter the number upto which want to print out the prime numbers."))

print("1 is neither prime nor composite but other prime numbers are:")

anothercount=0
count=0
list_of_prime =[]


for i in range(4,1000):
    for j in range(2,i):
        if (i%j==0):
            continue

        else:
            list_of_prime.append(i)
            count+=1
            anothercount+=1

        
        
    count=0 
        
    if (anothercount==userinput):
         break

    
print(len(list_of_prime))
print(list_of_prime)
print()


            



