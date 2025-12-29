class colour:
    clr="Black"

    def __init__(self):
        print(self.clr)



class brand():
    brnd="Roles Royce"
        
    def __init__(self):
        print(self.brnd)
        print("Hey what do you wnat")

        

class cost(brand):
    cst=50000000
    print()

   
    def __init__(self):
        super().__init__()
        print(f"Cost={self.cst}\n")




c=cost()
