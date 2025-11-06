# Base class
class Polygon:
    # method to render a shape
    def render(self):
        print("Rendering Polygon...")

# Derived class
class Square(Polygon):
    # method to render Square
    def render(self):
        print("Rendering Square...")

# Derived class
class Circle(Polygon):
    # method to render Circle
    def render(self):
        print("Rendering Circle...")

# create an object of Square
s1 = Square()
s1.render()   # Calls Square's render() method

# create an object of Circle
c1 = Circle()
c1.render()   # Calls Circle's render() method
