from abc import ABC, abstractmethod


# ABC (Abstract Base Class) on Pythoni baasklass abstraktsete klasside loomiseks.
# Abstraktset klassi ei saa otse luua — see määrab ainult ühise liidese alamklassidele.
class Shape(ABC):
    # @property ja @abstractmethod koos tähendavad, et iga alamklass PEAB
    # realiseerima area kui property. Kui alamklass seda ei tee, tekib TypeError.
    @property
    @abstractmethod
    def area(self):
        pass
