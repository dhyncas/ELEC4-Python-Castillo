#Name: CAstillo, Airish Dhyn D.
#Section: IV-BSIT A
#Activity: ELEC 4 - Set 2 - P6
#Date: December 3, 2026

#FACTORIAL
#Function to calculate the factorial of a number using recursion

#Base case: n is 0
#Recursive case: Factorial (n-1)

def factorial(n):
    if n == 0:
        return 1
    else:  
        return n * factorial(n-1)

#FIBONACCI
#Function to calculate the nth Fibonacci number using recursion

#Base case: the first two Fibonacci numbers are 0 and 1
#Recursive CAse: add the two prev Fibonnaci numbers

def fibonacci(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    return fibonacci(n-1) + fibonacci(n-2)   

#SUM NUMBERS
#Function to calculate the sum from 1 to n using recursion

#Base case: the sum of 0 is 0
#Recursive case: add n to the sum of (n-1)

def sum_numbers(n):
    if n == 0:
        return 0
    return n + sum_numbers(n - 1)

#SEARCH(ITEMS, TARGET)
#Function to search for a target vaue using recursion

#Base case: if the list is empty, return False
#Recursive case: search (items[1:], target)

def search(items, target):
    
    if not items:
        return False

    #Check if the first item is the target
    if items[0] == target:
        return True

    
    return search(items[1:], target)


#Main program
def main():
    while True:    
        print("\n----- RECURSION TOOLkit -----")
        print("1. Calculate Factorial")
        print("2. Fibonacci Sequence")
        print("3. Sum of Numbers")
        print("4. Search for an item")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

#FACTORIAL    
        if choice == "1":
            print("\nYou selected: Factorial")
            
            try:
                num = int (input("Enter a whole number: "))
                if num < 0:
                    print("Please enter a non-negative number.")
                else:
                    result = factorial(num)
                    print(f"The factorial of {num} is: {result}")

            except ValueError:
                print("Invalid input. Please enter a whole number.")

#FIBONNACI
        elif choice == "2":
            print("\nYou selected: Fibonacci Sequence")

            try:
                number = int(input("Enter how many Fibonacci terms you want to display: "))
                if number < 0:
                    print("Please enter a non-negative number.")
                else:
                    print("Fibonacci Sequence:")
                    
                    for i in range(number):
                        print(fibonacci(i), end=" ")
    
                    print()  # For a new line after the sequence
            except ValueError:
                print("Invalid input. Please enter a whole number. ")

#SUM NUMBERS
        elif choice == "3":
            print("\nYou selected: Sum of Numbers")
            
            try: 
                num = int(input("Enter a whole number: "))

                if num < 0:
                    print("Please enter a non-negative integer.")
                else:
                    result = sum_numbers(num)
                    print(f"The sum of numbers from 1 to {num} is: {result}")

            except ValueError:
                print("Invalid input. Please enter a whole number.")    
                
#SEARCH
        elif choice == "4":
            print("\nYou selected: Search for an item")
            
            try:
                items = input("Enter a list of items separated by spaces: ").split()
                target = input("Enter the item you want to search for: ")
                if search(items, target):
                    print(f"Item '{target}' found in the list.")
                else:
                    print(f"Item '{target}' not found in the list.")
            except ValueError:
                print("Invalid input. Please enter valid items.")

#EXIT
        elif choice == "5":
            print("Exiting the program. Babush!")
            break

        else:
            print("Invalid choice. Please select 1, 2, 3, 4, or 5.")



if __name__ == "__main__":
    main()
