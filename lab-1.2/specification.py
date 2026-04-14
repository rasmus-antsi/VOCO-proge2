class Specification:
    """Baasklass kõigile spetsifikatsioonidele."""

    def is_satisfied(self, item):
        raise NotImplementedError

    # __and__ dekoraatoriga saame kasutada & operaatorit kahe spetsifikatsiooni kombineerimiseks,
    # nt: large & blue loob automaatselt AndSpecification(large, blue)
    def __and__(self, other):
        return AndSpecification(self, other)


class ColorSpecification(Specification):
    def __init__(self, color):
        self.color = color

    def is_satisfied(self, item):
        return item.color == self.color


class SizeSpecification(Specification):
    def __init__(self, size):
        self.size = size

    def is_satisfied(self, item):
        return item.size == self.size


class AndSpecification(Specification):
    """Kombineerib mitu spetsifikatsiooni — kõik peavad kehtima."""

    def __init__(self, *specs):
        self.specs = specs

    def is_satisfied(self, item):
        return all(spec.is_satisfied(item) for spec in self.specs)
