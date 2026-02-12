# Encapsulation - (using __init__) practice of keeping attributes  and method private to prevent unwanted interference from outside the class.
class SecretStash:
    def __init__(self):
        self.__chocolate = 20  # Private attribute
    
    def take_chocolate(self):
        if self.__chocolate > 0:
            self.__chocolate -= 1
            print("One chocolate taken!")
        else:
            print("No chocolate left")

stash = SecretStash() # Define variable stash and assign SecretStash
stash.take_chocolate() # To execute the function

class Pet:
    def __init__(self, name):
        self.name = "Ice"
        self.__hunger = ("0 = full, 10 = very hungry")
        self.__energy = ("0 = tired, 10 = fully rested")
        self.__happiness = 0-10
    
    def eat(self):
        if self.__hunger >= 0:
            self.__hunger -= 3
        self.__happiness += 1
    
    def sleep(self):
        if self.__energy <= 10:
            self.__energy += 5
    
    def play(self):
        self.__energy -= 2
        self.__happiness += 2
        self.__hunger += 1

get_status = Pet("Rock")
print(get_status.name)





