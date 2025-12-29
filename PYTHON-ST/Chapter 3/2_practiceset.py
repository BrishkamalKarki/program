name=input('Enter the name:')
print('Good Afternoon!')
print(name)

print(f"Good Morning      {name}")


letter = '''  
Dear <|name|>, 
You are selected! 
<|Date|> 
'''
print(letter.replace("<|name|>", "Karna Raj Karki" ).replace("<|Date|>","2030/12/30"))

name_3="My  name is Karna  Raj  Karki"
print(name_3.count("  "))
print(name_3.find(" "))

name_2=name_3.replace("  ", " ")
print(name_2)

print("\tDear Harry,\nThis python course is nice. \nThanks!")