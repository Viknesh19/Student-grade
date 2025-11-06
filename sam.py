
#Suppose you are designing a program to manage student information for a tuition center. You want to represent different types of students in your program, such as regular students, advanced students, and premium students. All of these students share some common properties, such as their name and age, as well as some common behaviors, such as registering for classes and paying fees. However, they also have some unique properties and behaviors that distinguish them from one another. How would you use inheritance to design a class hierarchy to represent these different types of students?


class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        self.classes_registered = []
        self.fees_paid = 0

    def register_class(self, class_name):
        self.classes_registered.append(class_name)
        print("Registered for class: {}".format(class_name))

    def pay_fees(self, amount):
        self.fees_paid += amount
        print("Paid fees: {}".format(amount))

class RegularStudent(Student):
    def __init__(self, name, age):
        super().__init__(name, age)
        self.tuition_rate = 50

    def calculate_fee(self, num_classes):
        return self.tuition_rate * num_classes

class AdvancedStudent(Student):
    def __init__(self, name, age):
        super().__init__(name, age)
        self.tuition_rate = 75
        self.credit = 0

    def take_course(self, course_name):
        self.credit += 1
        self.classes_registered.append(course_name)
        print("Taken course: {}".format(course_name))

class PremiumStudent(Student):
    def __init__(self, name, age):
        super().__init__(name, age)
        self.tuition_rate = 100
        self.mentoring_hours = 0

    def receive_mentoring(self, hours):
        self.mentoring_hours += hours
        print("Received mentoring hours: {}".format(hours))

#John, 20 year old
#1. Create a RegularStudent object for the student above

john_student_01 = RegularStudent("John", 20)

numclass = input("Please enter the number of class: ")
fee_student_01 = john_student_01.calculate_fee(int(numclass))
print(f"Total fee: RM{fee_student_01:.2f}")
print("Total fee: RM{:.2f}".format(total_fee))


