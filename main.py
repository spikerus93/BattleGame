# Консольная игра "Битва героев"
from tkinter.font import names


class Hero:
    def __init__(self, name, health=100, attack_power=20):
        self.name = name
        self.health = health
        self.attack_power = attack_power

    def attack(self, other):
        print(f"Атакует другого героя {other.name}")

    def is_alive(self):
        return self.health > 0


class Game(Hero):
    def __init__(self, name, player, computer):
        super().__init__(name)
        self.player = player
        self.computer = computer

    def start(self):





