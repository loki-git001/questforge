from typing import Literal

from .item import Item
from .character import Character


class HealthPotion(Item):
    def __init__(self, heal_amount: int = 25) -> None:
        super().__init__()
        self.heal_amount = heal_amount

    def apply(self, character: "Character") -> str:
        character.heal(self.heal_amount)
        return f"{character.name} drinks a potion and heals {self.heal_amount} HP!"


class Weapon(Item):
    def __init__(self, name: str, bonus_attack: int):
        super().__init__()
        self.name = name
        self.bonus_attack = bonus_attack

    def apply(self, character: "Character") -> str:
        character.attack_power += self.bonus_attack
        return f"{character.name} equips {self.name} (+{self.bonus_attack} ATK)"


class Armour(Item):
    ARMOUR_DEFENSE = {"leather": 5, "iron": 10, "knight": 15}

    def __init__(self, name: Literal["leather", "iron", "knight"]) -> None:
        super().__init__()

        if name not in self.ARMOUR_DEFENSE:
            raise ValueError(f"Invalid armour type: {name}")

        self.name = name
        self.defense = self.ARMOUR_DEFENSE[name]

    def apply(self, character: "Character") -> str:
        character.increase_defense(self.defense)

        return f"{character.name} equips {self.name} armour " f"(+{self.defense} DEF)"
