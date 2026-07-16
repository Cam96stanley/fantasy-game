from bosses.boss import Boss
from models.attack import Attack

class Alpha_Werewold(Boss):
    def __init__(self):
        super().__init__(
            name = "Fenrik the Moonfang",
            health = 500
        )
        
        self.attacks = {
            "claw rend": Attack(
                "Claw Rend",
                damage=30
            ),
            "blood_frenzy": Attack(
                "Blood Frenzy",
                damage=45,
                cooldown=2
            ),
            "lunar_howl": Attack(
                "Lunar Howl",
                damate=65,
                cooldown=5
            )
        }