import random

scissors = (''' 
               _______
---'    ____)____
           ______)
        __________)
       (____)
---.__(___))
 ''')

rock = ('''
            _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
        ''')

paper = ('''
             _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
         ''')

print("Wanna play rock paper scissors against a computer, well ur at the right place")
input = (input("Type 0 to choose rock, 1 for paper and 2 for scissors: "))
print(input)
if input == "0":
    print('''---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
          ''')
elif input == "1":
    print('''---'    ____)____
           ______)
          _______)
         _______)
---.__________)
          ''')
else:
    print('''---'    ____)____
           ______)
        __________)
       (____)
---.__(___)
          ''')
    print("Computer choice:")

rock = 0
paper = 1
scissors = 2

computer_choice = random.randint(0, 2)
if computer_choice == 0:
    print(('''---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
          '''))
elif computer_choice == 1:
    print(('''---'    ____)____
           ______)
          _______)
         _______)
---.__________)
          '''))
else:
    print('''---'    ____)____
           ______)
        __________)
       (____)
---.__(___)
          ''')
