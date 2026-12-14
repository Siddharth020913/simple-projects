import random

print('''
.------.
/░░░░░░/|
/░░░░░░/ |   ____  _        _    ____ _  __   _  ___   ____ _  __
/░░░░░░/  |  | __ )| |      / \  / ___| |/ /  | |/ _ \ / ___| |/ /
.------.  |  |  _ \| |     / _ \| |   | ' /   | | | | | |   | ' / 

|A .--. | /  | |_) | |___ / ___ \ |___| . \ |_| | |_| | |___| . \ 
| /  \ | /   |____/|_____/_/   \_\____|_|\_\\___/ \___/ \____|_|\_\
|(_,_) |/    
| I  A|      
`------'
''')

cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
print("welcome to BlackJack")

def deal_card():
    cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
    card = random.choice(cards)
    return card

def compare(user_score, computer_score):
    if user_score == computer_score:
        return "Draw 🙃"
    elif computer_score == 0:
        return "Lose, opponent has Blackjack 😱"
    elif user_score == 0:
        return "Win with a Blackjack 😎"
    elif user_score > 21:
        return "You went over. You lose 😭"
    elif computer_score > 21:
        return "Opponent went over. You win 😁"
    elif user_score > computer_score:
        return "You win 😃"
    else:
        return "You lose 😤"

user_card = []
computer_card = []
computer_score = -1
user_score = -1
is_game_over = False

for _ in range(2):
    user_card.append(deal_card())
    computer_card.append(deal_card())

while not is_game_over:
    if sum(user_card) == 21 and len(user_card) == 2:
        user_score = 0
    else:
        if 11 in user_card and sum(user_card) > 21:
            user_card.remove(11)
            user_card.append(1)
        user_score = sum(user_card)

    if sum(computer_card) == 21 and len(computer_card) == 2:
        computer_score = 0
    else:
        if 11 in computer_card and sum(computer_card) > 21:
            computer_card.remove(11)
            computer_card.append(1)
        computer_score = sum(computer_card)
    
    print(f"Your cards{user_card}, current score : {user_score}")
    print(f"Computers First card: {computer_card[0]}")
    
    if user_score == 0 or computer_score == 0 or user_score > 21:
        is_game_over = True
    else:
        user_should_deal = input("Type y to get another card, tyoe n to pass: ")
        if user_should_deal == "y":
            user_card.append(deal_card())
        else:
            is_game_over = True

while computer_score != 0 and computer_score < 17:
    computer_card.append(deal_card())
    
    if sum(computer_card) == 21 and len(computer_card) == 2:
        computer_score = 0
    else:
        if 11 in computer_card and sum(computer_card) > 21:
            computer_card.remove(11)
            computer_card.append(1)
        computer_score = sum(computer_card)

print(f"Your final hand: {user_card}, final score: {user_score}")
print(f"Computer's final hand: {computer_card}, final score: {computer_score}")
print(compare(user_score, computer_score))
