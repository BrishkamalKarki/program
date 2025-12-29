'''Write a program to create a dictionary of Hindi words with values as their English 
translation. Provide user with an option to look it up! '''

'''dictionary={ 
    "maya": "love",
    "bhook": "hungry",
    "maanchhe": "human beings",
}

word=input("Enter the word in nepali of which you want the english translation among: maya, bhook, maanchhe\n " )

print(dictionary.get(word))'''

# Write a program to input eight numbers from the user and display all the unique numbers (once)
 
'''a=int(input("Enter 1st number: "))
b=int(input("Enter 2nd number: "))
c=int(input("Enter 3rd number: "))

set={a,b,c}
print(set)'''

# Can we have a set with 18 (int) and '18' (str) as a value in it?

set_1={18,'18'}
# print(set_1)

# Create an empty dictionary. 
# Allow 4 friends to enter their favorite language as value and use key as their names. 
# Assume that the names are unique

dict={} # empty dictionary
print()
a=input("Enter the language: ").capitalize()
b=input("Enter the name: ").capitalize()
c=input("Enter the language: ").capitalize()
d=input("Enter the name: ").capitalize()


dict.update({b: a  })
dict.update({d: c  })

print()
print(f"The favourite language of {b} is {dict.get(b)}.")
print(f"The favourite language of {d} is {dict.get(d)}.")
print()

# If the names of 2 friends are same; what will happen to the program in problem 6?
# this overwrites the value of the old same name with the new value of the recent same name

#If languages of two friends are same; what will happen to the program in problem 6?
# this runs the program  will run accurately

