from monsters.monster import Monster
from models.attack import Attack

class Skeleton_Warrior(Monster):
    def __init__(self):
        super().__init__(
            name = "Skeleton Warrior",
            health = 250
        )
        
        self.attacks = {
            "bone_strike": Attack(
                "Bone Strike",
                damage=15
            ),
            "rusty_sword": Attack(
                "Rusty Sword",
                damage=25,
                cooldown=1
            ),
            "grave_breaker": Attack(
                "Grave Breaker",
                damage=50,
                cooldown=4
            )
        }