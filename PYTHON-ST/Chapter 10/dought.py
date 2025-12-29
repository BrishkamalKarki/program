class parent:
    names="Karna"

    def __init__(self,names):
        print()
        self.name=names
        print(self.names)


a = parent("brishkamal")
print(a.name)


# only putting __init__ in the program, we can pass the values while creating the object, also we dont need to pass the value




class hari:
    nam='alnoe'
    def nato(self,nam):
        print(self.nam)


b=hari()
b.nato("haaeey")



# here a is a vaiable given to instantiate the class parent, and stores all the class attribute and acts as a pointer to the object
# self is the reference to the object parent, it is a object for which this method is being called --> self.name = a.name


