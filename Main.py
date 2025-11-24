import random

def roll():
    """
    :return: random number between 1 and 4
    """
    main_number = 1
    max_number  = 6
    roll_numbers = random.randint(main_number, max_number)
    return roll_numbers

while True:
    players = input("Enter the number of players: ")
    if players.isdigit():
        players = int(players)
        if 4 >= players >= 2:
            break
        else:
            print("The number of players must be between 2-4")

    else:
        print("Please enter a Vallid number")

players_scores =   [0 for _  in range(players)]
max_score = 50


while max(players_scores) < max_score:
    for player_idx in range(players):  #here the turn will done by person for one time!
        print("Player",player_idx+1,"turn has just started!  \n")
        current_score = 0
        print("your total score is",players_scores[player_idx],"\n")
        while True:
            answer = input("Would you like to roll the game? (y/n): ").lower()
            if answer != "y":
                break

            value  =  roll()
            if value == 1:
                print("You rolled a 1 Turn done !")
                current_score =0
                break
            else:
                print(f"You rolled a {value}")
                current_score += value

            print("Your Current Score: ", current_score)

        players_scores[player_idx] += current_score
        print("your totoal score is :", current_score)

max_score = max(players_scores)
idx_winner = players_scores.index(max_score)
print(50*"-")
print("The player",idx_winner+1,"has won!")



