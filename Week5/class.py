class Car:  # Declear a class
    color = "red"
    model = "BMW"

    # Method/ behaviour to display car details
    def drive(self): # (self) - refers to the instance of a class and is used to access attributes and mehods within the class
        print("The car is drivng")
    def stop(self):  # Another Method
        print("The car had stopped")
    
my_car = Car() # Create an instance of the Car class 
my_car.drive() # Call the drive method
my_car.stop()  # Call the stop method
print(my_car.color) # Access the color attribute 
print(my_car.model)  # Access the model attribute


# Constructor __init__ allows each object to start with specific values.
# Instance Variable - are specific to each object and can vary across objects.
class Person:
    # Constructor method to initialize the object
    def __init__(self,name,age,height):
        self.name = name # Instance variable for name
        self.age = age # Instance variable for age
        self.height = height # Instance variable for height

personDetails = Person ("Dan-Ice", 30, 54.5) # Create an instance of the Person class
print(personDetails.name) # Acces the name attribute
print(personDetails.age)   # Acces the age attribute
print(personDetails.height)  # Acces the height attribute

class Parent:
    def greet(self):
        print("Hello from Parent")

class Child(Parent):
    def greet(self):
        print("Hello from Child")
        Parent.greet(self)
        super().greet()

obj = Child()
obj.greet()