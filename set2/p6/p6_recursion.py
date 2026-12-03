#Name: CAstillo, Airish Dhyn D.
#Section: IV-BSIT A
#Activity: ELEC 4 - Set 2 - P6
#Date: December 3, 2026

#FACTORIAL
#Function to calculate the factorial of a number using recursion
def factorial(n):
    #Base case: factorial of 0 is 1
    if n == 0:
        return 1
    else:   #Recursive case: multiply n by the factorial of (n-1)
        return n * factorial(n-1)

#FIBONACCI
#Function to calculate the nth Fibonacci number using recursion
def fibonacci(n):
    #Base case: the first two Fibonacci numbers are 0 and 1
    if n == 0:
        return 0
    elif n == 1:
        return 1
    #Recursive CAse: add the two prev Fibonnaci numbers
    return fibonacci(n-1) + fibonacci(n-2)   

#SUM NUMBERS
#Function to calculate the sum from 1 to n using recursion

def sum_numbers(n):
    #Base case: the sum of 0 is 0
    if n == 0:
        return 0

    #Recursive case: add n to the sum of (n-1)
    return n + sum_numbers(n - 1)


#Main program
def main():
    while True:    
        print("\n----- RECURSION TOOLkit -----")
        print("1. Calculate Factorial")
        print("2. Fibonacci Sequence")
        print("3. Sum of Numbers")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

#FACTORIAL    
        if choice == "1":
            try:
                num = int (input("Enter a whole number: "))
                if num < 0:
                    print("Factorial is not defined for negative numbers.")
                else:
                    result = factorial(num)
                    print(f"The factorial of {num} is: {result}")

            except ValueError:
                print("Invalid input. Please enter a whole number.")

#FIBONNACI
        elif choice == "2":
            try:
                number = int(input("Enter how many Fibonacci terms you want to display: "))
                if number < 0:
                    print("Enter a whole number greater than to 0.")
                else:
                    print("Fibonacci Sequence:")
                    
                    for i in range(number):
                        print(fibonacci(i), end=" ")
    
                    print()  # For a new line after the sequence
            except ValueError:
                print("Invalid input. Please enter a whole number. ")

#SUM NUMBERS
        elif choice == "3":
            try: 
                num = int(input("Enter a whole number: "))

                if num < 0:
                    print("Please enter a non-negative integer.")
                else:
                    result = sum_numbers(num)
                    print(f"The sum of numbers from 1 to {num} is: {result}")

            except ValueError:
                print("Invalid input. Please enter a whole number.")    

#EXIT
        elif choice == "4":
            print("Exiting the program. Babush!")
            break

        else:
            print("Invalid choice. Please select 1, 2, 3, or 4.")



if __name__ == "__main__":
    main()
