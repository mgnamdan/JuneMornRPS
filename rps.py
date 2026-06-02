# ~~~~~~~~~~~~~~~~~~~~~~~~~
# HELPER FUNCTIONS AND IMPORTS
# ~~~~~~~~~~~~~~~~~~~~~~~~~
import random



# ~~~~~~~~~~~~~~~~~~~~~~~~~
# MAIN FUNCTION DEFINITION
# ~~~~~~~~~~~~~~~~~~~~~~~~~


# ~~~~~~~~~~~~~~~~~~~~~~~~~
# MAIN FUNCTION CALL
# ~~~~~~~~~~~~~~~~~~~~~~~~~







# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

# 1. GET COMP MOVE (X)
# 2. GET PLAYER MOVE (X)
# 3. DETERMINE WINNER

compChoice = random.randint(1, 3)
    # 1 -> ROCK
    # 2 -> PAPER
    # 3 -> SCISSORS

print("")
print("Choose rock, paper, or scissors: ")
playerChoice = input(" --> ").lower()


if playerChoice == "rock": 
    if compChoice == 1:
        print("You tie! The computer also chose rock!")
    elif compChoice == 2:
        print("You lose! Paper beats rock!")
    else:
        print("You win! Rock beats scissors!")

elif playerChoice == "paper":
    if compChoice == 1:
        print("You win! Paper beats rock!")
    elif compChoice == 2:
        print("You tie! The computer also chose paper!")
    else:
        print("You lose! Scissors beats paper!")

elif playerChoice == "scissors":
    if compChoice == 1:
        print("You lose! Rock beats scissors!")
    elif compChoice == 2:
        print("You win! Scissors beats paper!")
    else:
        print("You tie! The computer also chose scissors!")

else:
    print("That's not a real move!")

