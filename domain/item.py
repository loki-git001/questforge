from abc import ABC, abstractmethod
from .character import Character


class Item(ABC):
    @abstractmethod
    def apply(self, character: "Character") -> str:
        """Apply this item's effect to a character; return a description string."""
        pass