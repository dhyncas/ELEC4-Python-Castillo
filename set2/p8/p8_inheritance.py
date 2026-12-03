#Name: Castillo, Airish Dhyn D.
#Section: IV-BSIT A
#Activity: ELEC 4 - Set 2 - P7
#Date: December 4, 2026

#parent class
class Person:

    #initializes the name and age of the person
    def __init__(self, name, age):
        self.name = name 
        self.age = age

    #Method to introduce the person
    def introduce(self):
        print(f"Hello, my name is {self.name} and I am {self.age} years old.")

#child class that inherits from Person
class Student(Person):
    #initializes the name, age, and student_id of the student
    def __init__(self, name, age, student_id):
        super().__init__(name, age)  # Call the parent class constructor
        self.student_id = student_id

    #Method to introduce the student
    def introduce(self):
        print(f"Hello, my name is {self.name}, I am {self.age} years old, and my student ID is {self.student_id}.")


#child class that inherits from Person
class Teacher(Person):
    #initializes the name, age, and subject of the teacher
    def __init__(self, name, age, subject):
        super().__init__(name, age)  # Call the parent class constructor
        self.subject = subject

    #Method to introduce the teacher
    def introduce(self):
        print(f"Hello, my name is {self.name}, I am {self.age} years old, and I teach {self.subject}.") 

#create objects for Student and Teacher and call their introduce methods
person1 = Person("Cali Garcia", 20)
student1 = Student("Aiah Lopez", 27, "26-LN-0001")    
teacher1 = Teacher("Ms. Anna Smith", 37, "Mathematics")

person1.introduce()
student1.introduce()
teacher1.introduce()