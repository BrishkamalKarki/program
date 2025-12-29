
class maths:
    
    def __init__(self,c1,c2):
        self.c1=c1
        self.c2=c2

    def __add__(self,sefl):
        cn1=self.c1+sefl.c1
        cn2=sefl.c2+self.c2
        return maths(cn1,cn2) 
# result name ko object yesle banauxa and it passes to constructor and assigns as c1 and c2
 
    
    def __eq__(self,other):
        
        r1=self.c1==other.c1
        r2=self.c2==other.c2

        return r1 and r2


    
    


vec1=maths(3,3)
vec2=maths(5,-7)


result=vec1 + vec2
print(result.c1,result.c2)

res=vec1==vec2
print(res)
print(res)







