from math import pi

class Shape:
    def area(self):
        raise NotImplementedError("Subclasses must provide their own area() calculation.")

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return pi * self.radius**2

class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width


print("--- DEMO: Shape Hierarchy ---")
circ = Circle(radius=5)
rect = Rectangle(length=10, width=4)
shapes = [circ, rect]

for s in shapes:
    print(f"The area of the {s.__class__.__name__} is: {s.area():.2f}")

'''
Answers:
1. Polymorphism
2. We use the parent class for Code Reusability and Abstraction.
3. We would make the new Triangle class inherit from Shape and give it its own specific area() method.
'''