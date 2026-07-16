from monsters.monster import Monster
from models.attack import Attack

class Dark_Sorcerer(Monster):
    def __init__(self):
        super().__init__(
            name = "Dark Sorcerer",
            health = 200
        )
        
        self.attacks = {
            "shadow_bolt": Attack(
                "Shadow Bolt",
                damage=20
            ),
            "cursed_flame": Attack(
                "Cursed Flame",
                damage=35,
                cooldown=2
            ),
            "void_collapse": Attack(
                "Void Collapse",
                damage=75,
                cooldown=5
            )
        }