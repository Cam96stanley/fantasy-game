from heros.hero import Hero
from models.attack import Attack

class Rogue(Hero):
    def __init__(self):
        super().__init__(
            name = "Riven Blackthorn",
            health = 100
        )
        
        self.attacks = {
            "shadow_strike": Attack(
                "Shadow Strike",
                damage=30
            ),
            "poison_blade": Attack(
                "Poison Blade",
                damage=25,
                cooldown=2
            ),
            "death_mark": Attack(
                "Death Mark",
                damage=75,
                cooldown=5
            )
        }