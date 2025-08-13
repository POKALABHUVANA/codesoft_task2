# Simple Calculator


# Prompt the user for inputs
num1 = float(input("enter first number: "))
num2 = float(input("enter second number: "))

print("select operations:")
print("1.addition (+)")
print("2.subtraction (-)")
print("3.multiplication (*)")
print("4.division (/)")

choice = input("Enter choice (1/2/3/4): ")

# perform calculations based on user choice
if choice == '1':
    result = num1 + num2
    print(f"the result of addition is:",result)
    
elif choice == '2':
    result = num1-num2
    print(f"the result of subtraction is:",result)
    
elif choice == '3':
    result = num1*num2
    print(f"the result of multiplication is:",result)
    
elif choice == '4':
    if num2 != 0:
        result = num1 / num2
        print(f"the result of division is:",result)
    else:
        print("error! division by zero is not allowed.")
        
else:
    print("invalid choice! please select 1,2,3, or 4.")
