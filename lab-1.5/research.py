class Research:
    # Research saab konstruktoris RelationshipBrowser tüüpi objekti.
    # Ta ei tea, kas andmed on listis, failis või andmebaasis —
    # ta kasutab ainult find_all_children_of() meetodit.
    def __init__(self, browser):
        for child in browser.find_all_children_of("John"):
            print(f"John has a child called {child.name}.")
