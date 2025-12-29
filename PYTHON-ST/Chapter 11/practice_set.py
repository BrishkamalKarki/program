'''

# Create a class (2-D vector) and use it to create another class representing a 3-D vector

class vector_2D:
    print()
    component_x=7
    component_y=-8


vec=vector_2D()
print("The x and y components here is:",vec.component_x,vec.component_y)

class vector_3D(vector_2D):
    print()
    component_z=9

    def __init__(self):
        super().__init__()
        print()
        print("The x,y and z components now are:",self.component_x,self.component_y,self.component_z,"\n")

vec_=vector_3D()

'''

# Create a class ‘Pets’ from a class ‘Animals’ and further create a class ‘Dog’ from ‘Pets’. Add a method ‘bark’ to class ‘Dog’ 

'''class pet:
    pet_1='Dog'
    pet_2='Cat'
    pet_1_bark=-999    

character_dog=pet()      

                                                       
character_cat=pet()                                              
character_cat.bark=+999                                               

class dog(pet):

    def __init__(self):
        print(f"The level of bark character is {self.pet_1_bark}")

              
character=dog()             
      '''



# Create a class ‘Employee’ and add salary and increment properties to it
# Write a method ‘salaryAfterIncrement’ method with a @property decorator with a setter 
# which changes the value of increment based on the salary.

# But confusion

'''
class Employee:
    salary=999999

inf=Employee()
inf.inc=1
print(f"The salary after the increment is {inf.salary + inf.inc}")

'''


#  Write a class ‘Complex’ to represent complex numbers, along with overloaded 
# operators ‘+’ and ‘*’ which adds and multiplies them.
'''
class complex:

    def __init__(self,c1,c2):
        self.c1=c1
        self.c2=c2

    def __add__(self,other):
        c3=self.c1+other.c1
        c4=self.c2+other.c2
        return c3,c4
    
    def __mul__(self,other):
        c5=self.c1*other.c1+(-self.c2*other.c2)
        c6=self.c1*other.c2+self.c2*other.c1

        print()

        return c5,c6

algebra1=complex(3,2)
algebra2=complex(1,-3)


adres=algebra1+algebra2
print(f"The addition of the given complex number is {adres}.")

mulres=algebra1*algebra2
print(f"The multiplication of the given complex number is {mulres}.")




'''


# Write a class vector representing a vector of n dimensions. Overload the + and * 
# operator which calculates the sum and the dot(.) product of them. 

'''
class dimension:
    print()

    def __init__(self,v1,v2,v3,v4):
        self.v1=v1
        self.v2=v2
        self.v3=v3
        self.v4=v4


    def __add__(self,other):
        
        ads1=self.v1+other.v1
        ads2=self.v2+other.v2
        ads3=self.v3+other.v3
        return ads1,ads2,ads3,self.v4
        # return dimension(ads1,ads2,ads3)

    def __mul__(self,other):
        sot= self.v1*other.v1+self.v2*other.v2
        return sot
        
vec_1=dimension(1,3,4,0)
vec_2=dimension(0,4,2,0)

vecadds: int= vec_1+vec_2
a,b,c,d=vecadds
print("The vector addition of the given two vectors is",a,"i + ",b,"j + ",c,"k.",d)

vecdot: int= vec_1*vec_2
print("The dot product of the given vectors is",vecdot)'''

# print(vecadds.v1,vecadds.v2,vecadds.v3)






# Write __str__() method to print the vector as follows: 
                                #  7i + 8j +10k  
# Assume vector of dimension 3 for this problem.

'''
class jeryy:

    def __init__(self,a,b,c):
        self.a=a
        self.b=b
        self.c=c

    def __len__(self):
        return 3

    def __str__(self):
        return f"{self.a, self.b, self.c}"

vec=jeryy(3,4,5)
print(f"The dimension of the given vector is {len(vec)}.")
print(f"The given vector is",vec.a,"i+",vec.b,"j+",vec.c,"j.")



'''




# Override the __len__() method on vector of problem 5 to display the dimension of the 
# vector

