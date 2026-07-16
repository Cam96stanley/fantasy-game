from bosses.boss import Boss
from models.attack import Attack

class Abyssal_Kraken(Boss):
    def __init__(self):
        super().__init__(
            name = "Thalassor the Deepborn",
            health = 500
        )
        
        self.attacks = {
            "tentacle_crush": Attack(
                "Tentacle Crush",
                damage=30
            ),
            "tidal_wave": Attack(
                "Tidal Wave",
                damage=45,
                cooldown=2
            ),
            "abbysal_surge": Attack(
                "Abbysal Surge",
                damate=70,
                cooldown=5
            )
        }