from monsters.monster import Monster
from models.attack import Attack

class Shadow_Assassin(Monster):
    def __init__(self):
        super().__init__(
            name = "Shadow Assassin",
            health = 150
        )
        
        self.attacks = {
            "quick_cut": Attack(
                "Quick Cut",
                damage=20
            ),
            "venom_blade": Attack(
                "Venom Blade",
                damage=25,
                cooldown=2
            ),
            "death_from_shadows": Attack(
                "Death From Shadows",
                damage=50,
                cooldown=5
            )
        }