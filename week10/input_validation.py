while True:
    try:
        number = int(input("Enter a number: "))
        break  # This exits the loop only if the line above succeeds
    except ValueError:
        print("Invalid input. Please enter a number.")

print("Valid number entered:", number)
#ISM