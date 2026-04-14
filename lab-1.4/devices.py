from interfaces import Printer, Scanner


# MyPrinter implementeerib ainult Printer liidest — skaneerimist temalt ei nõuta
class MyPrinter(Printer):
    def print(self, document):
        print(f"Printing: {document}")


# Photocopier implementeerib nii Printer kui Scanner liidest,
# sest koopiamasin oskab mõlemat
class Photocopier(Printer, Scanner):
    def print(self, document):
        print(f"Photocopier printing: {document}")

    def scan(self, document):
        print(f"Photocopier scanning: {document}")


# MultiFunctionMachine ei implementeeri loogikat ise, vaid delegeerib
# töö edasi eraldi printer- ja scanner-objektidele
class MultiFunctionMachine(Printer, Scanner):
    def __init__(self, printer, scanner):
        self.printer = printer
        self.scanner = scanner

    def print(self, document):
        self.printer.print(document)

    def scan(self, document):
        self.scanner.scan(document)
