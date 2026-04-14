from abc import ABC, abstractmethod
from typing import Iterator


# Abstraktne klass, mis defineerib lepingu (contract) andmetele ligipääsuks.
# Kõrgema taseme klassid (nt Research) sõltuvad ainult sellest abstraktsioonist,
# mitte konkreetsest teostusest.
class RelationshipBrowser(ABC):
    @abstractmethod
    def find_all_children_of(self, name) -> Iterator:
        pass
