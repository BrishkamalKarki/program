try:
    name=int(input("Enter the number:"))

except Exception:
    print("Error!\nTry again.")

else:
    print(name)

finally:
    print("See? I automatically gets opened anyhow.")



