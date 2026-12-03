#Name: Castillo, Airish Dhyn D.
#Section: IV-BSIT A
#Activity: ELEC 4 - Set 2 - P7
#Date: December 4, 2026

#Class for storing student information
class Student:
    def __init__(self, name, student_id, grade, course, section):
        self.name = name
        self.student_id = student_id
        self.course = course
        self.section = section
        self.__grade = None  # Private attribute for grade
        self.set_grade(grade)  # Use the setter to validate and set the grade

#displays all info about the student
    def display_info(self):
        print("Student Name:", self.name)
        print("Student ID:", self.student_id)
        print("Course:", self.course)
        print("Grade:", self.__grade)

#updates the student's name, course, and section
    def update_info(self, new_name, new_course, new_section):
        self.name = new_name
        self.course = new_course
        self.section = new_section

#Returns the students private grade
    def get_grade(self):
        return self.__grade

#Change the students private grade if the new grade is valid
    def set_grade(self, new_grade):
        if (isinstance(new_grade, (int, float)) and 0 <= new_grade <= 100):
            self.__grade = new_grade
            print("Grade updated successfully.")

        else:
            print("Invalid grade. Please enter a value between 0 and 100.")   

#Subject class stores subject information
class Subject:
    def __init__(self, subject_code, subject_name, instructor):
        self.subject_code = subject_code
        self.subject_name = subject_name
        self.instructor = instructor 

#Displays the Sub info
    def display_subject_info(self):
        print("Subject Code:", self.subject_code)
        print("Subject Name:", self.subject_name)
        print("Instructor:", self.instructor)

#Section class stores section information
class Section:
    def __init__(self, name, subject):
        self.name = name
        self.subject = subject
        self.students = [] #list to store students in the section

    #Adds a student to the section
    def add_student(self, student):
        self.students.append(student)
        print(f"Student {student.name} added to section {self.name}.")

     #Displays all students in the section
    def display_students(self):
        print(f"Students in section {self.name}:")
        
        for student in self.students:   #for each student in the list of students, display their info
            student.display_info()
            print()  # Print a newline for better readability   

#Creates a subject object
subject1 = Subject("CS101", "Introduction to Computer Science", "Ms. Smith")

#create three student objects
student1 = Student("Alicia Mae Gomez", "26-LN-0001", 85, "BSIT", "A")
student2 = Student("Janna Lopez", "26-LN-0002", 92, "BSIT", "A")
student3 = Student("Charlie Brown", "26-LN-0003", 78, "BSIT", "A")

#Creates a section object and adds students to it
section27 = Section("A", subject1)

section27.add_student(student1)
section27.add_student(student2)  
section27.add_student(student3)

#Displays the subject info and all students in the section
subject1.display_subject_info() 

print()  # Print a newline for better readability
section27.display_students()

#Update one of the student's information and display the updated info
print("Updating student information...")   

student3.update_info("Charlie Brown Jr.", "BSIT", "B")

student3.set_grade(88)  # Update the grade for student3

#test invalid grade input
student3.set_grade(105)  # Invalid grade, should print an error message

#display all students again to see the updated information
print()  # Print a newline for better readability
section27.display_students()

