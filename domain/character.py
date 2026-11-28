from abc import ABC, abstractmethod
from .inventory import Inventory


class Character(ABC):
    def __init__(
        self,
        name: str,
        health: int,
        attack_power: int,
        defense: int = 0,
    ) -> None:
        self.name = name
        self.__max_health = max(0, health)
        self._health = max(0, self.__max_health)
        self.attack_power = attack_power
        self._defense = max(0, defense)
        self.inventory = Inventory()

    @property
    def health(self) -> int:
        return self._health

    @property
    def defense(self) -> int:
        return self._defense

    @property
    def is_alive(self) -> bool:
        return self._health > 0

    def take_damage(self, amount: int) -> None:
        if amount < 0:
            raise ValueError("Damage can't be less than 0")
        damage = max(0, amount - self._defense)
        self._defense -= min(self._defense, amount)
        self._health = max(0, self._health - damage)

    def describe(self) -> None:
        print(
            f"{self.name} \n\t{self.health} HP \n\t{self.defense} DEF \n\t{self.attack_power} ATK"
        )

    def attack(self, target: "Character") -> None:
        if not self.is_alive:
            return
        target.take_damage(self.attack_power)
        print(f"{self.name} attacks {target.name} for {self.attack_power} damage!")

    def heal(self, amount: int) -> None:
        if amount < 0:
            raise ValueError("Heal amount can't be less than 0")
        self._health = min(self._health + amount, self.__max_health)

    def increase_defense(self, amount: int) -> None:
        if amount < 0:
            raise ValueError("Defense increase cannot be negative")
        self._defense += amount

    @abstractmethod
    def special_ability(self, target: "Character") -> None:
        """Every concrete Character MUST define its own special move."""
        pass
