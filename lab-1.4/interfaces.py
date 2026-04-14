from abc import ABC, abstractmethod


# Iga liides sisaldab ainult ühte vastutust.
# Klassid implementeerivad ainult neid liideseid, mida nad päriselt vajavad.

class Printer(ABC):
    @abstractmethod
    def print(self, document):
        pass


class Scanner(ABC):
    @abstractmethod
    def scan(self, document):
        pass
