import random


class Generator:
    def generate(self, count):
        """Genereerib juhusliku listi numbritega 1-9."""
        return random.sample(range(1, 10), count)


class Splitter:
    def split(self, matrix):
        """Tagastab kõik read, veerud ja mõlemad diagonaalid."""
        size = len(matrix)
        results = []

        # Read
        for row in matrix:
            results.append(row)

        # Veerud
        for col in range(size):
            results.append([matrix[row][col] for row in range(size)])

        # Peadiagonaal (vasakult ülevalt paremale alla)
        results.append([matrix[i][i] for i in range(size)])

        # Kõrvaldiagonaal (paremalt ülevalt vasakule alla)
        results.append([matrix[i][size - 1 - i] for i in range(size)])

        return results


class Verifier:
    def verify(self, lists):
        """Kontrollib, kas kõigi alamlistide summad on võrdsed."""
        sums = [sum(lst) for lst in lists]
        return len(set(sums)) == 1


class MagicSquareGenerator:
    """Facade klass — peidab Generator, Splitter ja Verifier keerukuse
    ühe lihtsa generate() meetodi taha."""

    def __init__(self):
        self.generator = Generator()
        self.splitter = Splitter()
        self.verifier = Verifier()

    def generate(self, size):
        while True:
            # Genereerime juhuslikud arvud
            numbers = self.generator.generate(size * size)

            # Muudame 1D listi 2D maatriksiks
            matrix = [numbers[i * size:(i + 1) * size] for i in range(size)]

            # Splittime ridadeks, veergudeks ja diagonaalideks
            parts = self.splitter.split(matrix)

            # Kontrollime, kas kõik summad on võrdsed
            if self.verifier.verify(parts):
                return matrix


if __name__ == "__main__":

    gen = MagicSquareGenerator()
    square = gen.generate(3)

    for row in square:
        print(row)
