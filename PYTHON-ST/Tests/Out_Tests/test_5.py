# Logic gates without using and, or and not 

def and_gate(n_1,n_2) -> int:

    sum = n_1+n_2

    if (sum==2):
        return 1
    
    else:
        return 0


def or_gate(n_1,n_2) -> int:
    
    sum = n_1+n_2

    if (sum==0):
        return 0
    else:
        return 1
    
def not_gate(n_3) -> int:

    sum=n_3+n_3

    if (sum==2):
        return 0
    else: 
        return 1

print()
print("Enter the two input values among 1,0 for 'AND Gate' and 'OR Gate'.")

n_1: int = int(input("1st value:"))
n_2: int = int(input("2nd value:"))
print()

print("Enter the one input value among 1,0 for 'NOT Gate'.\n")
n_3: int = int(input(""))
print()

and_result: int = and_gate(n_1,n_2)

or_result: int = or_gate(n_1,n_2)

not_result: int = not_gate(n_3)

print(f" For 'AND GATE'\n The result for { n_1,n_2 } is { and_result}. \n ")
print(f" For 'OR GATE'\n The result for { n_1,n_2 } is { or_result}. \n")
print(f" For 'NOT GATE'\n The result for { n_3 } is { not_result}. \n")








