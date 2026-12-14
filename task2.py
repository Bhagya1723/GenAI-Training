num1 = int(input("Enter Number 1: "))
num2 = int(input("Enter Number 2: "))

if num1 < 0 and num2 < 0:
    print("No operation")
else:
    choice = input("Choose (+,-,#) : ")

if choice =='+':
    print(f"Addition : {num1 + num2}")

elif choice =='-':
    print(f"Subraction : {num1 + num2}")


elif choice =='*':
    print(f"Multiplication  : {num1 + num2}")

else:
    print("Invalid options:")