from models.character import Character

class Hero(Character):
    def __init__(self, name, health):
        super().__init(name, health)
        self.attacks = []
