from bosses.boss import Boss
from models.attack import Attack

class Demon_Lord(Boss):
    def __init__(self):
        super().__init__(
            name = "Azravel the World Ender",
            health = 500
        )
        
        self.attacks = {
            "hellfire_blade": Attack(
                "Hellfire Blade",
                damage=30
            ),
            "soul_reaper": Attack(
                "Soul Reaper",
                damage=45,
                cooldown=2
            ),
            "apocalypse": Attack(
                "Apocalypse",
                damate=75,
                cooldown=5
            )
        }