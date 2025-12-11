# Консольная игра "Битва героев"

import random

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

    def start(self, player, computer, amount):

        round_number = 1

        while round_number <= 3 and self.player.is_alive() and self.computer.is_alive():
            attack = random.choice([player, computer])

            print(f"\nРаунд №{round_number}")

            if attack == player:
                player.attack(computer)
                computer.health -= amount
                print(f"После атаки {player.name} у {computer.name} осталось здоровья: {computer.health}")
            else:
                computer.attack(player)
                player.health -= amount
                print(f"После атаки {computer.name} у {player.name} осталось здоровья: {player.health}")

            round_number += 1

        if not player.is_alive() and round_number == 3:
            print(f"player {player.name} победил!")
        elif not computer.is_alive() and round_number == 3:
            print(f"computer {computer.name} победил!")
        else:
            print("Победила дружба!:)")

        print("\nИгра закончена!")


if __name__ == "__main__":

        player = Hero("Player 1")
        computer = Hero("Computer 1")

        player.is_alive()
        computer.is_alive()

        game = Game("Герои меча и магии", player, computer)
        game.start(player, computer, 10)





