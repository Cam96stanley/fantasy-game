from monsters.monster import Monster

class Boss(Monster):
    def __init__(self, name, health):
        super().__init__(name, health)
        self.phase = 1
        
    def change_phase(self):
        self.phase += 1