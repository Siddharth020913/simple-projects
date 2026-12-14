import random

print('''
███╗   ██╗██╗   ██╗███╗   ███╗██████╗ ███████╗██████╗ 
████╗  ██║██║   ██║████╗ ████║██╔══██╗██╔════╝██╔══██╗
██╔██╗ ██║██║   ██║██╔████╔██║██████╔╝█████╗  ██████╔╝
██║╚██╗██║██║   ██║██║╚██╔╝██║██╔══██╗██╔══╝  ██╔══██╗
██║ ╚████║╚██████╔╝██║ ╚═╝ ██║██████╔╝███████╗██║  ██║
╚═╝  ╚═══╝ ╚═════╝ ╚═╝     ╚═╝╚═════╝ ╚══════╝╚═╝  ╚═╝
                                                      
 ██████╗ ██╗   ██╗███████╗███████╗██╗███╗   ██╗ ██████╗ 
██╔════╝ ██║   ██║██╔════╝██╔════╝██║████╗  ██║██╔════╝ 
██║  ███╗██║   ██║█████╗  ███████╗██║██╔██╗ ██║██║  ███╗
██║   ██║██║   ██║██╔══╝  ╚════██║██║██║╚██╗██║██║   ██║
╚██████╔╝╚██████╔╝███████╗███████║██║██║ ╚████║╚██████╔╝
 ╚═════╝  ╚═════╝ ╚══════╝╚══════╝╚═╝╚═╝  ╚═══╝ ╚═════╝ 
                                                        
       ██████╗  █████╗ ███╗   ███╗███████╗              
      ██╔════╝ ██╔══██╗████╗ ████║██╔════╝              
      ██║  ███╗███████║██╔████╔██║█████╗                
      ██║   ██║██╔══██║██║╚██╔╝██║██╔══╝                
      ╚██████╔╝██║  ██║██║ ╚═╝ ██║███████╗              
       ╚═════╝ ╚═╝  ╚═╝╚═╝     ╚═╝╚══════╝   
       ''')
numbers = [
    1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20,
    21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40,
    41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60,
    61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80,
    81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100
] 
random_number = random.choice(numbers)
number_of_guesses = 10

print("Im thinking of a Number between 1 to 100")

diffculty = input("Choose a difficulty, easy or hard:")

# Adding this print statment is just so that u can test this code out urself not that it ruins the game


if diffculty == "easy":
    number_of_guesses = 10
    print("You have 10 attepmts to guess the number")

else:
    number_of_guesses = 5
    print("You have 5 attempts to guess the number")



while number_of_guesses > 0:

    guess = int(input("Enter your guess: "))
        
    if guess < random_number:
        number_of_guesses -= 1  
        print("Too low.")
        print(f"You have {number_of_guesses} attempts left.\n")

    elif guess > random_number:
        number_of_guesses -= 1
        print("Too high.")
        print(f"You have {number_of_guesses} attempts left.\n")
    
    elif guess == random_number:
        print("Congratulations! You guessed it right!")

else:
    print(f"Game over! The correct number was {random_number}.")
