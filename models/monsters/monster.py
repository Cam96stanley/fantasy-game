from models.character import Character

class Monster(Character):
    def __init__(self, name, health):
        super().__init__(name, health)
        self.attacks = []