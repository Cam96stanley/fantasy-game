from heros.hero import Hero
from models.attack import Attack

class Mage(Hero):
    def __init__(self):
        super().__init__(
            name = "Alexei Dragoon",
            health = 100
        )
        
        self.attacks = {
            "arcane_bold": Attack(
                "Arcane Bold",
                damage=25
            ),
            "frostfire_nova": Attack(
                "Frostfire Nova",
                damage=35,
                cooldown=1
            ),
            "eclipse_cataclysm": Attack(
                "Eclipse Cataclysm",
                damate=60,
                cooldown=4
            )
        }