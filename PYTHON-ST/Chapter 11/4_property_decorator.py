class namer:

    @property
    def meth1(self):
        return f" {self.m1}, {self.m2}"
    
    @meth1.setter
    def meth1(self,value):
        self.name=value
        m1=value.split(" ")[0]
        m2=value.split(" ")[1]



nm=namer()
nm.meth1="Brishkamal Karki"
print(nm.m1,nm.m2)

# YO BUJHE LO XAINA