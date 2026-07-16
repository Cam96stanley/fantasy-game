from heros.hero import Hero
from models.attack import Attack

class Ranger(Hero):
    def __init__(self):
        super().__init__(
            name = "Lyra Greenvale",
            health = 100
        )
        
        self.attacks = {
            "precision_shot": Attack(
                "Precision Shot",
                damage=25
            ),
            "explosive_arrow": Attack(
                "Explosive Arrow",
                damage=40,
                cooldown=2
            ),
            "rain_of_arrows": Attack(
                "Rain of Arrows",
                damage=70,
                cooldown=4
            )
        }