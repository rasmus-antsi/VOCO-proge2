class Square:
    def __init__(self, side=0):
        self.side = side


def calculate_area(rc):
    return rc.width * rc.height


class SquareToRectangleAdapter:
    """Adapter "tõlgib" Square objekti selliseks, et calculate_area() saaks seda kasutada.
    Square klassil on ainult side, aga calculate_area ootab width ja height."""

    def __init__(self, square):
        self.square = square

    # @property dekoraatorid võimaldavad width ja height alati
    # viidata square.side praegusele väärtusele
    @property
    def width(self):
        return self.square.side

    @property
    def height(self):
        return self.square.side


if __name__ == "__main__":

    sq = Square(5)
    adapter = SquareToRectangleAdapter(sq)

    print(calculate_area(adapter))
