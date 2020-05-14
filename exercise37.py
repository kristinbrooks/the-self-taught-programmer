class Square:
    square_list = []

    def __init__(self, s1):     # doesn't pass on Udemy with message:
        self.s1 = s1            # __init__ missing 1 required positional argument: 's1'
        self.square_list.append(self)

    def calculate_perimeter(self):
        return 4 * self.s1

    def change_size(self, length_change):
        self.s1 += length_change
        return self.s1


square1 = Square(2)
square2 = Square(3)
print(Square.square_list)
square3 = Square(4)
print(Square.square_list)
