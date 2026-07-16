from bosses.boss import Boss
from models.attack import Attack

class Dark_Archmage(Boss):
    def __init__(self):
        super().__init__(
            name = "Malachar the Voidborne",
            health = 500
        )
        
        self.attacks = {
            "shadow_bolt": Attack(
                "Shadow Bolt",
                damage=25
            ),
            "arcane_ruin": Attack(
                "Arcane Ruin",
                damage=40,
                cooldown=2
            ),
            "void_collapse": Attack(
                "Void Collapse",
                damate=70,
                cooldown=5
            )
        }