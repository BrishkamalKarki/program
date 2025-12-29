# '''class Today:
#     time=12
#     def __init__(self,salary:int,work:str) -> None:    
        
#         self.apple=salary
#         self.ball=work
#         print()

        
# # Here, b and self both are the same object so object atribute of self is also the object attribute of b'''
# #  but class attribute can be used by any objects.'''


# # b: Today=Today(1,'al')
# # print(b.apple,b.ball,b.time) #self = b

# # new_day =Today(1, "al")
# # print(new_day.apple, new_day.ball,new_day.time)

# # print(b==new_day)

# # print( type(brishkamal))'''



# # aname=876
# # # cname=aname.upper()
# # # print(cname)
# # print(aname.isdigit())

# def calc_factorial(n: int) -> int:
#     counter =1
#     result =1
#     while(counter<=n and n>0):
#         result *=counter
#         counter +=1
#     return result
        
# def calc_permutation(n:int, r: int) -> int:
#     numerator: int = calc_factorial(n)
#     denominator: int = calc_factorial(n-r)
#     result: int = numerator/denominator
#     print(f"The required permutation : P({n},{r}) = {result}")
#     # return result
    
# def calc_combination (n: int, r: int) -> int:
#     numerator:int = calc_factorial(n)
#     denominator: int = calc_factorial(n-r)*calc_factorial(r)
#     result = numerator/denominator
#     print(f"The required combination: C({n},{r}) = {result}")
#     # return result
    
# user_input_n: int = int(input("Enter the value for n: "))
# user_input_r: int = int(input("Enter the value for r: "))

# calc_permutation(user_input_n, user_input_r)
# calc_combination(user_input_n, user_input_r)
        


# a="karnaraj"+"."+"karki"+"@gmail.com"
# print(a)