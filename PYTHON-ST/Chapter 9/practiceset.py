
# Write a program to read the text from a given file ‘poems.txt’ and find outwhether it contains the word ‘twinkle’.

'''with open ("poem.txt") as poem:
    line=poem.readline()
    while(line!=""):
        if ("twinkle" in line):
            print("Yes, there is word twinkle in the file named poem.txt")
            break
        line=poem.readline()
        '''

# The game() function in a program lets a user play a game and returns the score
# as an integer. You need to read a file ‘Hi-score.txt’ which is either blank or
# contains the previous Hi-score. You need to write a program to update the Hiscore whenever the game() function breaks the Hi-score.

'''def game():

    print()
    print("You are spinning.....")
    print()

    import random
    highsc=str(random.randint(1,99))

    print("Your score is",highsc)
    print()
    with open ("gamehisc.txt") as gamefile:
        line=(gamefile.readline())

    if (line==""):
        with open ("gamehisc.txt","w") as gamefile:
            gamefile.write(highsc)
             
             
    if (line!=""):
        if (int(line)<int(highsc)):
            with open ("gamehisc.txt","w") as gamefile:
                gamefile.write(highsc)

game()'''


# Write a program to generate multiplication tables from 2 to 20 and write it to thedifferent files. Place these files in a folder for a 13 – year old.
 
'''def mult_table():

    print()
    for i in range(1,3):
        with open (f"table_of_{i}.txt","w") as tables:
            for j in range(1,11):
                tables.write(f"{i}*{j}={i*j}")
                tables.write("\n")
        print()

print()

mult_table()
'''

# A file contains a word “Donkey” multiple times. You need to write a program which replace this word with ##### by updating the same file. 

'''def donkeyfile():



    with open ("msg.txt","r") as file:
        line=file.read()
    with open ("msg.txt","w") as file:
        if ("donkey" in line):
            linenew=line.replace("donkey","######")
            file.write(linenew)

print("\ndone\n")
                
donkeyfile()
'''

# Write a program to find out whether a file is identical & matches the content of another file.

'''def samecontchck():

    with open ("poem.txt") as file_1:
        line_1=file_1.read()

    with open ("msg.txt") as file_2:
        line_2=file_2.read()

    if (line_1 in line_2):
        print("The contents are the same in both file.")
    else:
        print("The contents are not the same in both file.")

samecontchck()

'''

#  Write a program to wipe out the content of a file using python.

def destroy():
    
    with open ("poem.txt") as file:
        line=file.read()
        content=line
    with open ("poem.txt","w") as file:
        print()
    
destroy()
