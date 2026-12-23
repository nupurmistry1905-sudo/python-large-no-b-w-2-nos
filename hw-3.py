numbers = [float(x) for x in input("Enter numbers separated by spaces: ").split()]

if not numbers:
    print("No numbers were entered.")
else:
    largest = max(numbers)
    print("Maximum value:", largest)
