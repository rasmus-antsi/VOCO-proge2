class BetterFilter:
    # filter meetod on generaator (yield), mis tagastab elemente ükshaaval,
    # mitte ei kogu kõiki tulemusi korraga listi
    def filter(self, items, spec):
        for item in items:
            if spec.is_satisfied(item):
                yield item
