#this is the dictionary

dict_1={"Name":"Karna Raj", "University":"Pulchowk", "Age":16}

print(dict_1)
print(dict_1.items())

d={} #this is an empty dictionary

print(dict_1.keys())
print(dict_1.values())



dict_1.update({"Age":17})
dict_1.update({"State":"Unmarried"})

print(dict_1.items())

print(len(dict_1))

print(f"I am {dict_1.get("Age")} years old now.")
print(f"I am {dict_1.get("Pulchowk")} years old now.")
