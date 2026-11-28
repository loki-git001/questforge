from domain.classes import Warrior, Mage, Rogue, Cleric
from domain.battle import total_party_damage
from domain.items import HealthPotion, Weapon, Armour


if __name__ == "__main__":

    # Create party
    warrior = Warrior("Bram")
    mage = Mage("Sylla")
    cleric = Cleric("Eldrin")
    rogue = Rogue("Kade")

    party = [warrior, mage, cleric, rogue]

    # Create training dummy
    dummy = Warrior("Training Dummy")

    # Distribute items through inventories
    warrior.inventory.add(Weapon("Flame Sword", 10))
    warrior.inventory.add(Armour("iron"))
    warrior.inventory.add(HealthPotion(30))

    mage.inventory.add(HealthPotion(25))
    mage.inventory.add(Weapon("Magic Staff", 5))

    cleric.inventory.add(Armour("knight"))
    cleric.inventory.add(HealthPotion(40))

    rogue.inventory.add(Weapon("Shadow Dagger", 8))
    rogue.inventory.add(Armour("leather"))

    # Display inventories
    print("=" * 50)
    print("PARTY INVENTORIES")
    print("=" * 50)

    for member in party:
        print(f"{member.name}: {member.inventory.list_items()}")

    # Use equipment
    print("\n" + "=" * 50)
    print("EQUIPPING ITEMS")
    print("=" * 50)

    print(warrior.inventory.use(0, warrior))
    print(warrior.inventory.use(0, warrior))

    print(mage.inventory.use(1, mage))
    print(rogue.inventory.use(0, rogue))
    print(rogue.inventory.use(0, rogue))
    print(cleric.inventory.use(0, cleric))

    # Damage characters to demonstrate healing
    warrior.take_damage(40)
    mage.take_damage(30)

    print("\n" + "=" * 50)
    print("USING HEALTH POTIONS")
    print("=" * 50)

    print(warrior.inventory.use(0, warrior))
    print(mage.inventory.use(0, mage))

    # Display updated character stats
    print("\n" + "=" * 50)
    print("PARTY STATS AFTER USING ITEMS")
    print("=" * 50)

    for member in party:
        member.describe()

    # Battle
    print("\n" + "=" * 50)
    print("BATTLE STARTS")
    print("=" * 50)

    total_party_damage(party, dummy)

    print("\n" + "=" * 50)
    print("BATTLE RESULTS")
    print("=" * 50)

    dummy.describe()