# Консольная игра "Битва героев"

class Hero:
    def __init__(self, name, health=100, attack_power=20):
        self.name = name
        self.health = health
        self.attack_power = attack_power

    def attack(self, other):
        print(f"Атакует другого героя {other.name}")

    def is_alive(self):
        return self.health > 0



