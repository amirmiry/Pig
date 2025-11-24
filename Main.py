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