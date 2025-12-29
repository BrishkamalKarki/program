# To find permutation and combination of the user given number




def factorial(num_2: int,  num_3: int) -> int:

    factorial_1: int=1
    factorial_2: int=1
    factorial_3: int=1

    for i in range(1,num_2+1):
        factorial_1=factorial_1*i
    print (factorial_1)
    

    t=num_2-num_3
    for j in range(1,t+1):
        factorial_2*=j
    print (factorial_2)

    for k in range(1, num_3+1):
        factorial_3*=k
    print (factorial_3)

    return factorial_1,factorial_2,factorial_3


def get_permutation_combination(n_value: int,n_r_fac: int,r_fac: int) -> int:

    print()

    permutation: int= n_value/n_r_fac

    combination: int= permutation/r_fac

    return permutation,combination

    
user_input_1: int=int(input("Enter the value of n :"))
user_input_2: int=int(input("Enter the value of r: "))


fac_1,fac_2,fac_3 = factorial(user_input_1,user_input_2)

perm,comb=get_permutation_combination(fac_1,fac_2,fac_3)

print(f"The permutation and the combination of the user given number is { perm} and {comb}.")