# --- Assignment 1: Design Your Own Class (Superhero) 🏗️ ---

class Superhero:
    """
    A class to represent a superhero, demonstrating encapsulation.
    Each superhero has a name, a secret identity, and a special power.
    """
    def __init__(self, name, secret_identity, special_power):
        """
        Constructor to initialize a new Superhero object with unique values.
        
        Args:
            name (str): The public superhero name.
            secret_identity (str): The hero's hidden true identity.
            special_power (str): The unique ability of the superhero.
        """
        # Encapsulation: We use a leading underscore to indicate
        # these attributes are intended to be private.
        self._name = name
        self._secret_identity = secret_identity
        self._special_power = special_power
    
    def get_public_info(self):
        """
        A method to expose only necessary information publicly.
        """
        return f"Hero: {self._name}, Power: {self._special_power}"
        
    def reveal_identity(self):
        """
        A method to reveal the secret identity.
        This demonstrates a controlled way to access a 'private' attribute.
        """
        return f"The true identity of {self._name} is {self._secret_identity}!"

# --- Inheritance Layer for the Superhero class ---

class Sidekick(Superhero):
    """
    A Sidekick class that inherits from the Superhero class.
    It adds a new attribute for the mentor's name.
    """
    def __init__(self, name, secret_identity, special_power, mentor):
        # Call the constructor of the parent class (Superhero)
        super().__init__(name, secret_identity, special_power)
        self.mentor = mentor
        
    def get_mentor_info(self):
        """
        A method to display the sidekick's mentor.
        """
        return f"Sidekick: {self._name}, Mentor: {self.mentor}"

# --- Activity 2: Polymorphism Challenge (Animals & Vehicles) 🎭 ---

class Vehicle:
    """
    A base class for vehicles with a common 'move' method.
    """
    def move(self):
        """
        A general move method. This will be overridden by child classes.
        """
        print("The vehicle is moving.")

class Car(Vehicle):
    """
    A Car class that inherits from Vehicle and defines its own 'move' method.
    """
    def move(self):
        print("Driving 🚗")

class Plane(Vehicle):
    """
    A Plane class that inherits from Vehicle and defines its own 'move' method.
    """
    def move(self):
        print("Flying ✈️")

class Animal:
    """
    A base class for animals with a common 'make_sound' method.
    """
    def make_sound(self):
        """
        A general method for making a sound.
        """
        print("The animal makes a sound.")
        
class Dog(Animal):
    """
    A Dog class that inherits from Animal and defines its own 'make_sound' method.
    """
    def make_sound(self):
        print("Woof! 🐶")

class Cat(Animal):
    """
    A Cat class that inherits from Animal and defines its own 'make_sound' method.
    """
    def make_sound(self):
        print("Meow! �")


# --- Demonstration of the classes and polymorphism ---

if __name__ == "__main__":
    print("--- Assignment 1: Class Design ---")
    
    # Create an instance of the Superhero class
    superman = Superhero("Superman", "Clark Kent", "Flight and Super Strength")
    print(superman.get_public_info())
    print(superman.reveal_identity())
    
    # Create an instance of the Sidekick class (demonstrates inheritance)
    robin = Sidekick("Robin", "Dick Grayson", "Master of Acrobatics", "Batman")
    print(robin.get_public_info())
    print(robin.get_mentor_info())
    
    print("\n--- Activity 2: Polymorphism Challenge ---")

    # Create a list of different objects that share a common method
    items = [Car(), Plane(), Dog(), Cat()]
    
    # Iterate through the list and call the 'move' or 'make_sound' method on each object.
    # The appropriate method is called automatically based on the object's type.
    for item in items:
        # Check if the object has a 'move' method
        if hasattr(item, 'move'):
            item.move()
        # Check if the object has a 'make_sound' method
        elif hasattr(item, 'make_sound'):
            item.make_sound()
