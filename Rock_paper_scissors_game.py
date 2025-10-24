#Rock Paper Scissors Game

#Here we are defining the list of choices, such as rock paper or scissors. We are also asking the user to input their selection and returning a print statement that verifes their input.
#If the user chooses an invalid input, the first line will run in the if statement, prompting them they are a silly goose. Otherwise, elif statements will run to assign a value
choices = ["rock", "paper", "scissors"]
user_input = input ("Enter rock, paper, or scissors: ").lower()
if user_input not in choices:
    print("Silly Goose! That's not an option, please try again!")
    exit ()
elif user_input == "rock":
    user_choice = 0
    print("You are as going to smash things up as a rock!")
elif user_input == "paper":
    user_choice = 1
    print("You selected to be as smooth as paper!")
elif user_input == "scissors":
    user_choice = 2
    print("You are trying to slice it up with scissors!")

#Here we are importing a random library and assigning a random choice. The F string print statement outputs the computer's random selection.
import random
computer_choices = ["rock", "paper", "scissors"]
computer_choice = random.randint(0, 2)
print(f"The computer chose: {choices[computer_choice]}")

#Lastly, the two choices go through comparison operators to determine the winner of the game. 
if user_choice == computer_choice:
    print ("Bummer! You tied")
elif (user_choice == 0 and computer_choice == 2) or (user_choice == 1 and computer_choice == 0) or (user_choice == 2 and computer_choice == 1):
    print ("Well done! You beat the computer!!")     
else:
    print ("Oh no! The computer wins!")
