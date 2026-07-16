from heros.hero import Hero
from models.attack import Attack

class Paladin(Hero):
    def __init__(self):
        super().__init__(
            name = "Lucian Everguard",
            health = 100
        )

        self.attacks = {
            "holy_strike": Attack(
                "Holy Strike",
                damage=20
            ),
            "radiant_smite": Attack(
                "Radiant Smite",
                damage=35,
                cooldown=1
            ),
            "divine_judgment": Attack(
                "Divine Judgment",
                damage=60,
                cooldown=5
            )
        }
