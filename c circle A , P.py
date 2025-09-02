class circle:
    def __init__(self,radius):
        self.radius=radius
    def area(self):
        return(22/7)*self.radius**2# area=pir2
    def perimeter(self):
        return 2*(22/7)*self.radius# perimeter=2pir  
c1 =circle(5)  
print(c1.area())  
print(c1.perimeter())

         