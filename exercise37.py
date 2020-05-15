class Square:
    square_list = []

    def __init__(self):
        self.square_list.append(self)


square1 = Square()
square2 = Square()
print(Square.square_list)
square3 = Square()
print(Square.square_list)
