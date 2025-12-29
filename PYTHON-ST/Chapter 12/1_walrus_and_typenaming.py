
# This is called walrus operator

'''if (n :=len([999,23,00,35,56,1000.5,357])) > 4:
    print(f"The list is too long.")
    print(n)
else:
    print("The list is short.")  '''


# This is type defination

name :str="Brishkamal"
number :int=999

from typing import List, Tuple, Set, Dict, Union

lst_of_gpa :List[float]=(3.96,3.91,3.85,3.65,3,20)

marks :Tuple[int]=[23,45,60,56,59,12,7]

about_me :Tuple[int,str,float]=["Brishkamal Karki",17,3.9,3,85]
print(about_me)

roll_no :Dict[str,int]={"Karna":27,"Ram":26,"Hari":34}

hoav :Union[str,int,float]="Ram 123"
print(hoav)
hoav =124
print(hoav) 


