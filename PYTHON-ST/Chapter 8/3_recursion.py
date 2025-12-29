# To print the factorial of the given number

def fac(n):
    m=n
    if n==0 or n==1:
        return (1)
    else:
        return n*fac(n-1)
    
n=(int(input("Enter the number:")))

print(f"The factorial of the {n} is {fac(n)}.")


'''
n=5
5*fac(4) - 4*fac(3) - 3*fac(2) - 2*fac(1) - return 1
                                 2*1
                      3*3
           4*9
5*36      
return 120

'''


