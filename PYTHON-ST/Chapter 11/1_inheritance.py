
class parent:
    name="Karna"

    def prt(self):
        print(self.name)

class child(parent):
    

    def chd(self):
        print(self.name)

a = parent()
a.prt() 
print()

b = child()
b.chd()



print("\n \n \n ")

# This is multiple inheritance

class colour:
    clor="Black"

class brand:
    brnd="Roles Royce"

class cost(colour,brand):
    cst=50000000

    print()

    def inf(self,clr,cst):
        print(self.clor)
        self.clr=clr
        self.cst=cst
        

        # print(f" Color={self.clr } \n Brand={self.brnd } \n Cost={self.cst}\n")

a=colour()
b=brand()
c=cost()
c.inf("Grey",70000000)
print(f"  Color={c.clr } \n Brand={b.brnd } \n Cost={c.cst}\n ")



        

