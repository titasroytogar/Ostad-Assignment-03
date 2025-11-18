# Base Class
class Person:
    def show(self):
        print("I am a Person")

# -------- Single Inheritance --------
class Student(Person):
    def show(self):
        print("I am a Student (overridden from Person)")

# -------- Multilevel Inheritance --------
class CollegeStudent(Student):
    def show(self):
        print("I am a College Student (overridden again)")

# -------- Hierarchical Inheritance --------
class Teacher(Person):
    def show(self):
        print("I am a Teacher (different child of Person)")
        

# ---------- Testing the classes ----------
print("Single Inheritance:")
s = Student()
s.show()

print("\nMultilevel Inheritance:")
cs = CollegeStudent()
cs.show()

print("\nHierarchical Inheritance:")
t = Teacher()
t.show()

