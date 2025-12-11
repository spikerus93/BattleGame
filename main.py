# Консольная игра "Битва героев"

import random

class Hero:
    def __init__(self, name, health=100, attack_power=20):
        self.name = name
        self.health = health
        self.attack_power = attack_power

    def attack(self, other):
        print(f"{self.name} атакует {other.name}")
        other.health -= self.attack_power
        print(f"После атаки {other.name} осталось здоровья: {other.health}")

    def is_alive(self):
        return self.health > 0


class Game(Hero):
    def __init__(self, name, player, computer):
        super().__init__(name)
        self.player = player
        self.computer = computer


    def start(self, rounds=3):

        """
        Запускает серию из трёх раундов, ведя учёт побед.
        """
        player_wins = 0
        computer_wins = 0

        for i in range(rounds):
            print(f"\nРаунд №{i + 1}:")
            self.player.health = 100
            self.computer.health = 100

            while self.player.is_alive() and self.computer.is_alive():
                attacker = random.choice([self.player, self.computer])
                target = self.player if attacker == self.computer else self.computer
                attacker.attack(target)

            winner = self.player if player.is_alive else self.computer
            if winner == self.player:
                player_wins += 1
            else:
                computer_wins += 1

        if player_wins > computer_wins:
            print(f"\nОбщий победитель: {self.player.name} Результаты: ({player_wins}-{computer_wins})")
        elif computer_wins > player_wins:
            print(f"\nОбщий победитель: {self.computer.name} ({computer_wins}-{player_wins})")
        else:
            print("\nНичья!")

        print("\nИгра закончена!")


if __name__ == "__main__":

        player = Hero("Геракл")
        computer = Hero("Квантом")

        player.is_alive()
        computer.is_alive()

        game = Game("Герои меча и магии", player, computer)
        game.start(player, computer)





