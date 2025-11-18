# --------- Encapsulation + Method Overloading ---------
class Student:
    def __init__(self, name, marks):
        self.__name = name      # private attribute
        self.__marks = marks    # private attribute

    # Getter for name
    def get_name(self):
        return self.__name

    # Setter for name
    def set_name(self, name):
        self.__name = name

    # Getter for marks
    def get_marks(self):
        return self.__marks

    # Setter for marks
    def set_marks(self, marks):
        self.__marks = marks

    # Method overloading simulation using default arguments
    def show_info(self, detail=False):
        if detail:
            print(f"Student Name: {self.__name}, Marks: {self.__marks}")
        else:
            print(f"Student Name: {self.__name}")


# --------- Another Class for Multiple Inheritance ---------
class Teacher:
    def __init__(self, name, subject):
        self.name = name
        self.subject = subject

    def show_teacher(self):
        print(f"Teacher Name: {self.name}, Subject: {self.subject}")


# --------- Multiple Inheritance Class ---------
class SchoolMember(Student, Teacher):
    def __init__(self, student_name, marks, teacher_name, subject):
        Student.__init__(self, student_name, marks)
        Teacher.__init__(self, teacher_name, subject)

    def show_all(self):
        print("----- School Member Details -----")
        self.show_info(detail=True)
        self.show_teacher()


# ------------------ Testing ------------------

# Encapsulation + Method Overloading
s1 = Student("Titas", 95)
s1.show_info()          # default (no detail)
s1.show_info(detail=True)  # with detail

# Multiple Inheritance
member = SchoolMember("Karim", 88, "Mr. Rahim", "Math")
member.show_all()
