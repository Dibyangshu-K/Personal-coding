class fruit:
    def __init__(self, name, color):
        self.name = name
        self.color = color
        
    # instance meathod    
    def intro(self):
        print("Hello, I am", self.name)
        print("I am the color", self.color)
        


# Object Creation        
apple = fruit('Apple', 'Red')
# Calling Function
apple.intro()