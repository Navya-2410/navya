class shape:
    def Area(self):
        return"calculates area"
class circle(shape):
    def area(self):
        return"area of circle"
class square(shape):
    def area(self):
        return"area of square"
a=circle()
b=square()
print(a.Area())
print(a.area())
print(b.Area())
print(b.area())
