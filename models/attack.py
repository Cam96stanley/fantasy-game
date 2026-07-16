class Attack():
    def __init__(self, name, damage, cooldown=0):
        self.name = name
        self.damage = damage
        self.cooldown = cooldown
        self.current_cooldown = 0
        
    def can_use(self):
        return self.current_cooldown == 0
    
    def use(self):
        if not self.can_use():
            return None
        
        self.current_cooldown = self.cooldown
        return self.damage
    
    def reduce_cooldown(self):
        if self.current_cooldown > 0:
            self.current_cooldown -= 1