
# f = open("msg.txt")
'''msg = f.read()
print(msg)'''

'''line=f.readlines()
print(line,type(line))'''

'''

line=f.readline()
print(line,type(line))

line=f.readline()
print(line)

line=f.readline()
print(line)

line=f.readline()
print(line)

line=f.readline()
print(line=="")


f.close() '''


'''f=open("newfile.txt","w")
f.write("Hey myan! Whats up.")
f.close()
'''

'''file=open("msg.txt")

line=file.readline()
while(line!=""):
    print(line)
    line=file.readline()

file.close()
'''

'''f=open("msg.txt","a")

f.write("\n so are you exicited?\nthen let's start the today's show\nshow is finished")

print()

f.close()'''


# This can also be done

# with open("msg.txt") as file:
#     line=file.readline()
#     while(line!=""):
#         print(line)
#         line=file.readline()

with open("msg.txt") as file:
    # lines=file.readlines()
    # all_content=file.read()
    line=file.readline()
    # print(lines)
    print(line)
    # print(all_content)
