from enum import Enum


class Person:
    def __init__(self, name):
        self.name = name


class Relationship(Enum):
    PARENT = 0
    CHILD = 1
