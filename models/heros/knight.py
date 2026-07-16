from heros.hero import Hero
from models.attack import Attack

class Knight(Hero):
    def __init__(self):
        super().__init__(
            name="Sir Joseph",
            health=100,
        )

        self.attacks = {
            "shield_bash": Attack(
                "Shield Bash",
                damage=15,
                cooldown=1
            ),
            "sword_swipe": Attack(
                "Sword Swipe",
                damage=20
            ),
            "lightning_slash": Attack(
                "Lightning Slash",
                damage=30,
                cooldown=3
            )
        }
