from bosses.boss import Boss
from models.attack import Attack

class Dragon(Boss):
    def __init__(self):
        super().__init__(
            name = "Vaelthoryx the Ashen Wyrm",
            health = 500
        )
        
        self.attacks = {
            "claw_rend": Attack(
                "Claw Rend",
                damage=35
            ),
            "inferno_breath": Attack(
                "Inferno Breath",
                damage=60,
                cooldown=2
            ),
            "ancient_flame": Attack(
                "Ancient Flame",
                damage=65,
                cooldown=5
            )
        }
        
        