
#Name: Castillo, Airish Dhyn D.
#Section: IV-BSIT A
#Activity: ELEC 4 - Set 2 - P5
#Date: December 3, 2026


#File where student records will be stored
file_name = "students.txt"


#Function to load existing student records
def load_students():
    students = []

    try:
        with open(file_name, "r") as file:
            for line in file:
                data = line.strip().split("|")

                if len(data) == 4:
                    student = {
                        "id": data[0],
                        "name": data[1],
                        "course": data[2],
                        "average": data[3]
                    }

                    students.append(student)

    except FileNotFoundError:
        print("Student file not found. Starting with an empty list.")

    return students


#Function to save all student records
def save_students(students):
    with open(file_name, "w") as file:
        for student in students:
            file.write(
                student["id"] + "|" +
                student["name"] + "|" +
                student["course"] + "|" +
                student["average"] + "\n"
            )


#Function to add a new student
def add_student(students):
    print("\n----- ADD STUDENT -----")

    student_id = input("Enter student ID: ").strip()

    #Check if ID already exists
    for student in students:
        if student["id"] == student_id:
            print("Student ID already exists.")
            return

    name = input("Enter full name: ").strip()
    course = input("Enter course/section: ").strip()

    if not student_id or not name or not course:
        print("Please fill in all information. Student record not added.")
        return

    try:
        average = float(input("Enter general average: "))

        if average < 0 or average > 100:
            print("Average must be between 0 and 100.")
            return

    except ValueError:
        print("Invalid input. Please enter a number.")
        return

    #Create a new student record
    student = {
        "id": student_id,
        "name": name,
        "course": course,
        "average": str(average)
    }

    students.append(student)

    #Append the new record to the text file
    with open(file_name, "a") as file:
        file.write(
            student["id"] + "|" +
            student["name"] + "|" +
            student["course"] + "|" +
            student["average"] + "\n"
        )

    print("Student record added successfully!")


#Function to display all student records
def display_students(students):
    print("\n----- ALL STUDENT RECORDS -----")

    if len(students) == 0:
        print("No student records found.")
        return

    for student in students:
        print("\nStudent ID:", student["id"])
        print("Full Name:", student["name"])
        print("Course/Section:", student["course"])
        print("General Average:", student["average"])

    print("\nTotal Students:", len(students))


#Function to search for a student using ID
def search_student(students):
    print("\n----- SEARCH STUDENT -----")

    student_id = input("Enter student ID to search: ").strip()

    for student in students:
        if student["id"] == student_id:
            print("\nStudent Found!")
            print("Student ID:", student["id"])
            print("Full Name:", student["name"])
            print("Course/Section:", student["course"])
            print("General Average:", student["average"])
            return

    print("Student not found.")


#Function to update student information
def update_student(students):
    print("\n----- UPDATE STUDENT -----")

    student_id = input("Enter student ID to update: ").strip()

    for student in students:
        if student["id"] == student_id:

            print("\nStudent found!!")
            print("Leave the input blank to keep the current information.")

            name = input("Enter new full name: ").strip()
            course = input("Enter new course/section: ").strip()
            average = input("Enter new general average: ").strip()

            #Validate the new average before changing the record
            if average != "":
                try:
                    new_average = float(average)

                    if new_average < 0 or new_average > 100:
                        print("Average must be between 0 and 100.")
                        return

                except ValueError:
                    print("Invalid average. Please enter a number.")
                    return

            #Update only the information entered by the user
            if name != "":
                student["name"] = name

            if course != "":
                student["course"] = course

            if average != "":
                student["average"] = str(new_average)

            #Save the updated records to the file
            save_students(students)

            print("Updated successfully!")
            return

    print("Student not found.")


#Main Menu
def main():
    students = load_students()
    
    while True:
        print("\n----- STUDENT INFORMATION SYSTEM -----")
        print("1. Add Student")
        print("2. Display All Students")
        print("3. Search Student by ID")
        print("4. Update Student Information")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student(students)

        elif choice == "2":
            display_students(students)

        elif choice == "3":
            search_student(students)

        elif choice == "4":
            update_student(students)

        elif choice == "5":
            print("Thank you for using the Student Information System!")
            break

        else:
            print("Invalid choice. Please select from 1 to 5.")


#Run the main program
if __name__ == "__main__":
    main()
