num = int(input("Enter any number: "))

check_sign = "Positive" if num > 0 else ("Negative" if num < 0 else "Zero")
print(f"The number is {check_sign}")

print("-" * 30)

if num != 0:
    if num % 2 == 0:
        print("It is an Even number.")
    else:
        print("It is an Odd number.")
else:
    print("Cannot check even or odd because the number is zero.")