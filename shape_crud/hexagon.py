from shape import Shape
from math import sqrt

class Hexagon(Shape):
    def __init__(self, shape_id, shape_type, side):
        super().__init__(shape_id, shape_type)
        self.side = side

    def get_area(self):
        return ((3 * sqrt(3)) / 2) * (self.side ** 2)

    def get_perimeter(self):
        return self.side * 6

    def to_dict(self):
        return {
            "id": self.id, 
            "type": self.type, 
            "side": self.side
            }
    
