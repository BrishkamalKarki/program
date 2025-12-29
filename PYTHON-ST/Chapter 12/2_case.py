
def hunter(mohta):
    match mohta:
        case "Ram":
            return "12 years old"
        case "Sita":
            return "11 years old"
        case _:
            return "Invalid name"


tggpt:str=input("Enter the name:").capitalize()
print(hunter(tggpt))