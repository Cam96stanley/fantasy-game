from monsters.monster import Monster
from models.attack import Attack

class Goblin(Monster):
    def __init__(self):
        super().__init__(
            name = "Goblin Raider",
            health = 100
        )

        self.attacks = {
            "rusty_slash": Attack(
                "Rusty Slash",
                damage=10
            ),
            "sneaky_stab": Attack(
                "Sneaky Stab",
                damage=15,
                cooldown=1
            ),
            "goblin_rampage": Attack(
                "Goblin Rampage",
                damage=30,
                cooldown=3
            )
        }
