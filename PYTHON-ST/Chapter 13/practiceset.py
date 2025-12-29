
# Create two virtual environments, install few packages in the first one. How do you 
# create a similar environment in the second one? 


# vyaena


#  Write a program to input name, marks and phone number of a student and format it 
# using the format function like below: 
# “The name of the student is Harry, his marks are 72 and phone number is 99999888”

'''name=input("Enter the name:")
marks=float(input("Enter the marks:"))
ph_no=int(input("Enter the phone number:"))


sentence="The name of the student is {}, his marks is {} and phone number is {}".format(name,marks,ph_no)
print(sentence)'''

#  A list contains the multiplication table of 7. write a program to convert it to vertical 
# string of same numbers. 

'''l=[7*i for i in range(1,11)]
ls=[str(item) for item in l]

ls_str="\n".join(ls)
print(ls_str)
    '''

#  Write a program to filter a list of numbers which are divisible by 5.


'''LisT=[item for item in range(1,101)]

def devby5(n):
    if(n%5==0):
        return True
    return False


dev_num=filter(devby5,LisT)
print(list(dev_num))'''

#  Write a program to find the maximum of the numbers in a list using the reduce 
# function. 


'''from functools import reduce
list=[5,334,3,9,6,199]

def gret(a,b):
    if (a>b):
        return a
    else:
        return b




print("The greatest number in the given list is ",reduce(gret,list))'''





# 6. Run pip freeze for the system interpreter. Take the contents and create a similar 
# virtualenv. 

"""
reduce(gret,list))
"""


# 7. Explore the ‘Flask’ module and create a web server using Flask & Python.    

''' do this from flask website'''           

from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello_world():
    return "<p>Hello, World!" \
    " My name is Karna Raj Karki and currently studying at pulchwok campus.</p>" 
 
 
app.run()



