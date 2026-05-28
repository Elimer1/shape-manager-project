import json
from hexagon import Hexagon
from rectangle import Rectangle
from square import Square
from triangle import Triangle
from circle import Circle

class ShapeManager:
    def __init__(self):
        self.shapes = []
        self.load_from_json()

    def create_shape(self, shape):
        self.shapes.append(shape)
        self.save_to_json()

    def get_all_shapes(self):
        return self.shapes

    def update_shape(self, shape_id, new_data):
        for i, shape in enumerate(self.shapes):
            if shape.id == shape_id:
                for num in new_data:
                    if num <= 0:
                        raise ValueError("Input cannot be number less than 0")
                try:
                    self.shapes[i] = type(shape)(shape.id, shape.type, *new_data)
                    self.save_to_json()
                    return True
                except TypeError:
                    raise TypeError("You entered the incorrect amount of data")
        return False


    def delete_shape(self, shape_id):
        for shape in self.shapes:
            if shape.id == shape_id:
                self.shapes.remove(shape)
                self.save_to_json()
                return True
        return False


    def save_to_json(self):
        dict_list = []
        for shape in self.shapes:
            dict_list.append(shape.to_dict())
        with open("shapes.json", "w") as file:
            json.dump(dict_list, file)

    def load_from_json(self):
        SHAPE_CLASSES = {
            "square": Square, 
            "circle": Circle, 
            "hexagon": Hexagon, 
            "rectangle": Rectangle, 
            "triangle": Triangle
        }

        try:
            with open("shapes.json", "r") as file:
                dict_list = json.load(file)
                for shape in dict_list:
                    shape_type = SHAPE_CLASSES[shape["type"].lower()]
                    self.shapes.append(shape_type(**shape))

        except( FileNotFoundError, json.JSONDecodeError):#if file doesnst exist or is empty/corrupt
            self.shapes = []
