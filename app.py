# Imports
import os
import time
import random

# class


class MemoryGame:

    def __init__(self):
        self.score = 0

    def clear_screen(self):
        os.system("cls" if os.name == "nt" else "clear")

    def generate_numbers(self, length):
        numbers = []
        for i in range(length):
            numbers.append(random.randint(0, 9))
        return numbers

    def play_round(self, level):

        numbers = self.generate_numbers(level)

        print("Memorize these numbers")
        print(numbers)

        time.sleep(5)
        self.clear_screen()

        user_input = input("Enter Numbers Seprated by spaces: ")
        user_numbers = list(map(int, user_input.split()))

        if user_numbers == numbers:
            print("✅ Correct")
            self.score += 1
            return True
        else:
            print("❌ Wrong")
            print("Correct numbers were: ", numbers)
            return False

    def start_game(self):

        print("🧠 Welcome to the Memory Challenge Game!")

        level = 3

        while True:
            print(f"\nLevel {level}")
            result = self.play_round(level)

            if result:
                level += 1
            else:
                break

        print("\n Game Over")
        print(f"Your Score: {self.score}")


game = MemoryGame()
game.start_game()
