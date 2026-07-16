from bosses.boss import Boss
from models.attack import Attack

class Lich_King(Boss):
    def __init__(self):
        super().__init__(
            name = "Mordrath the Eternal",
            health = 500
        )
        
        self.attacks = {
            "soul_drain": Attack(
                "Soul Drain",
                damage=20
            ),
            "curse_of_decay": Attack(
                "Curse of Decay",
                damage=35,
                cooldown=2
            ),
            "death_nova": Attack(
                "Death Nova",
                damate=60,
                cooldown=5
            )
        }