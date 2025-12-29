PI=3.314 # This makes the 'PI' a global variable

def global_variable():
    # global  PI (This makes PI again a global variable)
    PI=180 # This is a local variable
    print(PI)

     
print(PI)
global_variable()
