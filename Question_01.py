# Create a class 
class Student:
    
    # Default + Parameterized constructor
    def __init__(self, name="Unknown", ID=0):
        self.name = name
        self.ID = ID

    # Method to display details
    def show(self):
        print(f"Student Name: {self.name}, ID: {self.ID}")

    # Empty placeholder method
    def extra_method(self):
        pass


# Creating objects
s1 = Student()                 # Uses default constructor
s2 = Student("Titas", 101)     # Uses parameterized constructor

# Displaying details
s1.show()
s2.show()

