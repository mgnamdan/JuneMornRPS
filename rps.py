# ~~~~~~~~~~~~~~~~~~~~~~~~~
# HELPER FUNCTIONS AND IMPORTS
# ~~~~~~~~~~~~~~~~~~~~~~~~~
import random


def determineWinner(playerChoice):

    if playerChoice == "dynamite":
        return 1
    else:
        compChoice = random.randint(0, 2)
            # 0 -> ROCK
            # 1 -> PAPER
            # 2 -> SCISSORS
        if playerChoice == "rock": 
            playerChoice = 0
        elif playerChoice == "paper":
            playerChoice = 1
        else:
            playerChoice = 2

        print("")
        print(f"playerChoice: {playerChoice}")
        print(f"compChoice: {compChoice}")
        print("")
        return ((playerChoice - compChoice + 1) % 3) - 1
    

def printResults(winner):
    if winner == 1:
        print("Congratulations, you beat the computer!")
    elif winner == 0:
        print("Good try! You tied the computer!")
    else:
        print("Better luck next time! The computer won!")



# ~~~~~~~~~~~~~~~~~~~~~~~~~
# MAIN FUNCTION DEFINITION
# ~~~~~~~~~~~~~~~~~~~~~~~~~
def main():
    # 1. GET COMP MOVE (X)
    # 2. GET PLAYER MOVE (X)
    # 3. DETERMINE WINNER

    appOn = True

    while appOn:

        print("")
        print("Play a game of RPS? (y/n)")
        playGame = input(" --> ").lower()

        if playGame in ["no", "n", "exit", "quit"]:
            appOn = False
        else:

            validPMove = False
            while not validPMove:
                print("")
                print("Choose rock, paper, or scissors: ")
                playerChoice = input(" --> ").lower()

                if playerChoice in ["rock", "paper", "scissors", "dynamite"]:
                    validPMove = True
                else:
                    print("That's not a valid move!")

            printResults(determineWinner(playerChoice))



# ~~~~~~~~~~~~~~~~~~~~~~~~~
# MAIN FUNCTION CALL
# ~~~~~~~~~~~~~~~~~~~~~~~~~
main()

# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~