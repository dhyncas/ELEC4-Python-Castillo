#Name: Castillo, Airish Dhyn D.
#Section: IV-BSIT A
#Activity: ELEC 4 - Set 2 - P8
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

#STUDENT
#child class that inherits from Person
class Student(Person):
    #initializes the name, age, and student_id of the student
    def __init__(self, name, age, student_id):
        super().__init__(name, age)  # Call the parent class constructor
        self.student_id = student_id

    #Method to introduce the student
    def introduce(self):
        print(f"Hello, my name is {self.name}, I am {self.age} years old, and my student ID is {self.student_id}.")

#TEACHER
#child class that inherits from Person
class Teacher(Person):
    #initializes the name, age, and subject of the teacher
    def __init__(self, name, age, subject):
        super().__init__(name, age)  # Call the parent class constructor
        self.subject = subject

    #Method to introduce the teacher
    def introduce(self):
        print(f"Hello, my name is {self.name}, I am {self.age} years old, and I teach {self.subject}.") 

#Objects from the classes
person1 = Person("Karylle Domingo", 27) 
student1 = Student("Sarah Rome", 20, "26-LN-0001")
teacher1 = Teacher("Charlie Puth", 40, "Physics")

#Polymorphism demonstration using a list
people = [person1, student1, teacher1]

#call the introduce method for each person in the list
for person in people:
    person.introduce()  

#My program shows inheritance by creating a parent class Person
#and two child classes which are Student and Teacher that inherit from Person.
#Both child classes has super().__init__() to initalize the attributes.
#Polymorphism is shown by storing different objects in one list and calling introduce()in a loop.
#Each object produces a different output depending on its class.

