from shape_manager import ShapeManager
from hexagon import Hexagon
from rectangle import Rectangle
from square import Square
from triangle import Triangle
from circle import Circle

sm = ShapeManager()
if sm.get_all_shapes():
    unique_id = sm.get_all_shapes()[-1].id +1
else:
    unique_id = 1

shapes_dict = {
        1:("circle", Circle),  
        2:("square", Square), 
        3:("rectangle", Rectangle), 
        4:("triangle", Triangle), 
        5:("hexagon", Hexagon)
        }

while True:
    try:
        action = int ((input("""
        Choose an Option (1-5) 
        1.Add shape 
        2.Show all shapes
        3.Update shape
        4.Delete shape
        5.Exit 
                            """)))
        
        if action not in range(1,6):
            raise ValueError()

    except ValueError:
        print("Please enter a valid number between 1-5")
        continue
    
    if action == 5:
        break

    if action == 2:
        if not sm.get_all_shapes():
            print("No shapes exist in the list")
            continue
        else:
            for shape in sm.get_all_shapes():
                for key, value in shape.to_dict().items():
                    if key == "id":
                        key = "ID"
                    else:
                        key = key.title()
                        
                    if type(value) == str:
                        value = value.title()

                    print(f"{key}: {value}")
                print(f"Area: {shape.get_area()}")
                print(f"Perimeter: {shape.get_perimeter()}")
                print()
            continue

    if action == 1:
        try:
            shape_num = int((input("""
            Choose a shape(1-5) 
            1.Circle 
            2.Square
            3.Rectangle
            4.Triangle
            5.Hexagon
                            """)))
            if shape_num not in range(1,6):
                raise ValueError()

        except ValueError:
            print("Please enter a valid number between 1-5")
            continue
            
        measurements = input("Enter the measurement/s for the shape separated by a space").split()
        try:
            sm.create_shape(shapes_dict[shape_num][1](unique_id, shapes_dict[shape_num][0], *[float(num) for num in measurements]))
            unique_id += 1
            continue
        except ValueError:
            print("Invalid Input: Input can only be numbers")
            continue
        except TypeError:
            print("Invalid amoutn of data entered")
            continue

    if action == 4:
        try:
            id_to_delete = int(input("Enter the ID of the shape youd like to delete. "))
        except ValueError:
            print("Invalid ID input")
            continue
        if sm.delete_shape(id_to_delete):
            print("Shape deleted successfully")
        else:
            print("The ID doesnt exist in the list")
        continue

    if action == 3:
        try:
            id_to_update = int(input("Enter ID of shape to update. "))
            fields_to_update = input("Enter the new measurements. ").split()
            if sm.update_shape(id_to_update, [float(num) for num in fields_to_update]):
                print("Updated successfully")
            else:
                print("The ID does not exist in the list")
            continue

        except ValueError as e:
            print(e)
            continue

        except TypeError as e:
            print(e)
            continue
