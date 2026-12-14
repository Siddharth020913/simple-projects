import random


stages = [
    """
  +---+

  |   |
  O   |
 /|\\  |
 / \\  |
      |
=========
""",
    """
  +---+

  |   |
  O   |
 /|\\  |
 /    |
      |
=========
""",
    """
  +---+

  |   |
  O   |
 /|\\  |
      |
      |
=========
""",
    """
  +---+

  |   |
  O   |
 /|   |
      |
      |
=========
""",
    """
  +---+

  |   |
  O   |

  |   |
      |
      |
=========
""",
    """
  +---+

  |   |
  O   |
      |
      |
      |
=========
""",
    """
  +---+

  |   |
      |
      |
      |
      |
=========
"""
]

lives = 6
word_list = ["Cat", "dog", "sun", "hat", "ball", "star", "book", "fish", "frog", "tree", "banana", "guitar", "planet", "wizard", "puzzle", "rocket", "castle", "jacket", "silver", "jazz", "rhythm", "sphinx", "crypt", "pixel", "syllable"]

chossen_word = random.choice(word_list)


place_holder = ""
word_length = len(chossen_word)
for position in range(word_length):
    place_holder += "_"
print(place_holder)

game_over = False
correct_letter = []
while not game_over:

    guess = input("Guess a letter: ").lower()
    display = ""
    for letter in chossen_word:
        if letter == guess:
            display += letter
            correct_letter.append(letter)
        elif letter in correct_letter:
            display += letter
        else:
            display += "_"
    print(display)

    if guess not in chossen_word:
        lives -= 1
        if lives == 0:
            game_over = True
            print("game over, try again next time")

    if "_" not in display:
        print("you win!")

    print(stages[lives])

    print(chossen_word)
