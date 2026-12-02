#Name: CAstillo, Airish Dhyn D.
#Section: IV-BSIT A
#Activity: ELEC 4 - Set 2 - P6
#Date: December 3, 2026


#FACTORIAL RECURSION TOOLKIT

#Function to calculate the factorial of a number using recursion
def factorial(n):
    #Base case: factorial of 0 is 1
    if n == 0:
        return 1
    else:   #Recursive case: multiply n by the factorial of (n-1)
        return n * factorial(n-1)

#Main program
def main():
    while True:    
        print("\n----- RECURSION TOOLkit -----")
        print("1. Calculate Factorial")
        print("2. Exit")

        choice = input("Enter your choice (1-2): ")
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

        elif choice == "2":
            print("Exiting the program. Babush!")
            break

        else:
            print("Invalid choice. Please select 1 or 2.")

if __name__ == "__main__":
    main()
