# This code continually asks the user to enter a number
# and calculates the average of the valid numbers entered
# using the while loop

total = 0
count = 0

while True:
    number = int(input("Please enter a valid number: "))

    if number == -1:
        exit()  # Exit the loop when -1 is entered

    if number == 0:
        print("Invalid input. Please enter another valid number")
        continue  # Skip 0 and ask for another number

    total += number
    count += 1
    if count > 0:
        average = total / count
        print(f"The average of the valid numbers entered is: {average}")
    else:
        print("No valid numbers were entered.")
