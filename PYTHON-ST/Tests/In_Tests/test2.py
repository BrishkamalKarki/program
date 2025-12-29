
# TO PRINT 'K' PATTERN FROM '*'

def pattern_K():
    print()

    choice=input("Dou you want the pattern of k from *?(Y/N)")
    if ('Y' in choice):

        print("*"*17)
        print("*"*17)
        print("**",end="")
        print(" "*13,end="")
        print("**")

        
        t=5
        for i in range(5):
            
            print("**  ",end="")
            print("*"*3,end="")
            t-=1
            print(" "*t,end="")
            print("**",end="")
            print(" "*2,end="")
            print("**")

        print("**  *****  **")
    
        t=-1
        for i in reversed(range(0,5)):
            
            print("**  ",end="")
            print("*"*3,end="")
            t+=1
            print(" "*t,end="")
            print("**",end="")
            print(" "*2,end="")
            print("**")

        print("**",end="")
        print(" "*13,end="")
        print("**")
        print("*"*17)
        print("*"*17)
        

    else:
        print("Kasto yaar Y maa thichnu parthyo ni feri thich.")

    print()
pattern_K()