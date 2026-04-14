from browser import RelationshipBrowser
from models import Relationship


# Relationships on konkreetne teostus, mis realiseerib RelationshipBrowser abstraktsiooni.
# Sisemine andmestruktuur (list of tuples) on peidetud — väliskood ei pea seda teadma.
class Relationships(RelationshipBrowser):
    def __init__(self):
        self.relations = []

    def add_parent_and_child(self, parent, child):
        self.relations.append((parent, Relationship.PARENT, child))
        self.relations.append((child, Relationship.CHILD, parent))

    def find_all_children_of(self, name):
        for r in self.relations:
            if r[0].name == name and r[1] == Relationship.PARENT:
                yield r[2]
