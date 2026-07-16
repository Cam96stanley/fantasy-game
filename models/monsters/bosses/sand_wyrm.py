from bosses.boss import Boss
from models.attack import Attack

class Sand_Wyrm(Boss):
    def __init__(self):
        super().__init__(
            name = "Zarok the Buried Terror",
            health = 500
        )
        
        self.attacks = {
            "venom_spit": Attack(
                "Venom Spit",
                damage=20
            ),
            "burrow_strike": Attack(
                "Burrow Strike",
                damage=40,
                cooldown=2
            ),
            "devouring_maw": Attack(
                "Devouring Maw",
                damate=70,
                cooldown=5
            )
        }