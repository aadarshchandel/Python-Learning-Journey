class Shape:
    def area(self):
        raise NotImplementedError("Subclass must implemented area()")
class Rectangle(Shape):
    def __init__(self,width,height):
        self.width,self.height=width,height
    def area(self):
        return self.width * self.height
class Circle(Shape):
    def __init__(self,radius):
        self.radius=radius
    def area(self):
        return 3.14 * self.radius ** 2
class Triangle(Shape):
    def __init__(self,base,height):
        self.base,self.height=base,height
    def area(self):
        return 0.5 * self.base * self.height
shapes = [Rectangle(4,5), Circle(3),Triangle(4,3)]
for shape in shapes:
    print(f"{type(shape).__name__}: area = {shape.area():.2f}")