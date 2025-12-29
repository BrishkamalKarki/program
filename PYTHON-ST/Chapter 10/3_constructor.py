
class about:

    def __init__(self):
        print("This is the answer.\n")



    def prblm(self):
        for i in range(0,self.num): # This is dunder method which is called automatically whenever any object is initiated
            print(i+1)

    num: int= 10

    

problem: about=about()
problem.prblm()





