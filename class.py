# Parent class
class dad:
    
    def __init__(self, eyes, agressive):
        self.eyes = eyes
        self.agressive = agressive
        
        
    def display(self):
        print("Your eye color is", self.eyes)
        print("Your are agressive", self.agressive)
        print("Your name is", self.name)
        
        
# Child class
class son(dad):
    
    def __init__(self, name, age, eyes, agressive):
        self.name = name
        self.age = age
        
        # invoking the __init__ of parent class
        # to access its attributes
        super().__init__(eyes, agressive)
        
obj = son("Penguin", 8, "blue", True)
        
obj.display()