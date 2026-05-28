from shape import Shape
from math import pi

class Circle(Shape):
    def __init__(self, shape_id, shape_type, radius):
        super().__init__(shape_id, shape_type)
        self.radius = radius

    def get_area(self):
        return pi * (self.radius**2)

    def get_perimeter(self):
        return pi * self.radius * 2

    def to_dict(self):
        return {
            "id": self.id, 
            "type": self.type, 
            "radius": self.radius
            }
    
