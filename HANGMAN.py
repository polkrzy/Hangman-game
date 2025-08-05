from mimetypes import guess_extension
from traceback import print_tb

from Tools.scripts.dutree import display
from wonderwords import RandomWord
import os

stages = [
    """
     +---+
     |   |
         |
         |
         |
         |
    =======""",
    """
     +---+
     |   |
     O   |
         |
         |
         |
    =======""",
    """
     +---+
     |   |
     O   |
     |   |
         |
         |
    =======""",
    """
     +---+
     |   |
     O   |
    /|   |
         |
         |
    =======""",
    """
     +---+
     |   |
     O   |
    /|\  |
         |
         |
    =======""",
    """
     +---+
     |   |
     O   |
    /|\  |
    /    |
         |
    =======""",
    """
     +---+
     |   |
     O   |
    /|\  |
    / \  |
         |
    ======="""
]
display_list = []
used_letters = []
game_over = False
display = ""
max_life = life = 6
random_word = RandomWord().word()

#print(random_word)

for letter in random_word:
	display += "_"
	display_list.append("_")

print("Welcome in Hangman game")

while not game_over:
	display_new = ""
	is_correct = False

	print(display)
	chosen_letter = input("Guess a letter please: ").lower()
	used_letters.append(chosen_letter)
	print(f"You have {life} for {max_life} life")

	i=0
	for letter in random_word:
		if letter == chosen_letter:
			display_list[i] = chosen_letter
			is_correct = True
			if "_" not in display_list:
				game_over = True
				print("You win")
		i += 1
	print(display_list)
	if not is_correct:
		life -= 1
		print(stages[max_life-life])
		if life == 0:
			game_over = True
			print("You lose")

	for sign in display_list:
		display_new += sign

	print(display_new)
	print(f"You have {life} for {max_life} life")
























#def clear_screen():
#	os.system('cls' if os.name == 'nt' else 'clear')

# game_over = False
# random_word = RandomWord().word()
# invisble_word = []
# random_word_lenght = len(random_word)
#
# for sign in range(0,random_word_lenght):
# 	invisble_word.append("_ ")
#
# print("Welcome in Hangman game!")
# print("Your word to guess: ")
# #print(random_word)
# print(invisble_word)
# life = 7
# correct_letters_number = 0
# used_letters = []
#
# while not game_over:
# 	is_correct = False
# 	user_letter = input("Give a letter please: ").lower()
# 	used_letters.append(user_letter)
# 	#print(user_letter)
# 	for number in range(0, random_word_lenght):
# 		letter = random_word[number]
# 		if letter == user_letter:
# 			invisble_word[number] = letter
# 			is_correct = True
# 			for letter_used in used_letters:
# 				if not letter_used == user_letter:
# 					correct_letters_number += 1
# 	print(correct_letters_number)
# 	if correct_letters_number == random_word_lenght:
# 		game_over = True
# 		print("You win!")
# 	if not is_correct:
# 		life -= 1
# 		is_correct = False
# 		print(f"You have {life} life")
# 		if life == 0:
# 			game_over = True
# 			print("Game over. You lose")
#
# 	#clear_screen()
#
# 	print(invisble_word)
# 	print("Yours letters: ")
# 	print(user_letter)