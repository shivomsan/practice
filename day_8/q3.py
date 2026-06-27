class Circle():
    def _init_(self, r):
        self.r = r
    def area(self):
        return ((self.r)**2)*3.14
    def perimeter(self):
        return 2*3.14*(self.r)
    def comp(self):
        area = 3.14*((self.r)**2)
        perimeter = 2*3.14*(self.r)
        if area >perimeter:
            print(f"Greater is Area:{area}")
        else:
            print(f"Greater is perimeter:{perimeter}")
    
circle = Circle(1)
print(f"Area of circle : {circle.area()}")
print(f"Perimeter of circle : {circle.perimeter()}")
circle.comp()