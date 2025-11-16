import random

print("Welcome to the rock-paper-scissors game by Debayan")

# List of valid choices
list1 = ["rock", "paper", "scissors"]

def deal():
    # Take user input and convert to lowercase
    ziomo = input("Enter either rock, paper, or scissors: ").lower()
    
    # Validate input
    if ziomo not in list1:
        print("Invalid choice! Please try again.")
        return
    
    # Random choice for computer
    ziomo2 = random.choice(list1)
    print(f"Computer chose: {ziomo2}")
    
    # Determine the result
    if ziomo == ziomo2:
        print("It's a tie!")
    elif (
        (ziomo == "rock" and ziomo2 == "scissors") or
        (ziomo == "paper" and ziomo2 == "rock") or
        (ziomo == "scissors" and ziomo2 == "paper")
    ):
        print("You win! 🎉")
    else:
        print("You lose 😢")

# Play the game
deal()



