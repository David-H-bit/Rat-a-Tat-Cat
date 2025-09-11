import random
import time

def stop_after_turn(player_cards_visible):
    print(f"\nYour deck is currently {player_cards_visible}!\n")
    time.sleep(1)
    final = input("Would you like to stop after this turn (type n (no) to continue, anything else to quit)?\n")
    if final.lower() == "n":
        print("\nThe round will continue!\n")
        time.sleep(0.5)
        return True
    else:
        print("\nYou chose to end your turns this round! The round will end after the opponent picks a card\n")
        time.sleep(0.5)
        return False

def take_two(player_cards, player_cards_visible, new_card, full_deck):
    print("\nYou will be able to take 2 cards in a row now!\n")
    cards_left = 2
    while cards_left > 0:
        new_card = full_deck.pop(random.randrange(len(full_deck)))  
        print(f"\nYour bonus draw is: {new_card}\n")
        pick_choice = ""
        while pick_choice == "":
            pick_choice = input("Would you like to use this card or not (y or n)?\n")
            if pick_choice not in ["y", "n"]:
                print("\nPlease enter a valid choice only!\n")
                pick_choice = ""
                time.sleep(1)
    
        if pick_choice.lower() == "y":
            replace_choice = -1
            while replace_choice == -1:
                replace_choice = input("\nWhich card would you like to replace it with(1, 2, 3 or 4)?\n")
                if int(replace_choice) not in [1, 2, 3, 4]:
                    print("\nPlease enter a valid choice only!\n")
                    time.sleep(1)
                    replace_choice = -1

            if int(replace_choice) in [1, 2, 3, 4]:
                index = int(replace_choice) - 1
                player_cards_visible[index] = new_card
                player_cards[index] = new_card
        cards_left -= 1

    return stop_after_turn(player_cards_visible)

def peek_card(player_cards, player_cards_visible, new_card):
    print("\nYou can now pick a random card to become visible!")

    card_to_peek = -1
    while card_to_peek == -1:
        card_to_peek = input("Enter which card you'd like to see (1, 2, 3 or 4)\n")
        if int(card_to_peek) not in [1, 2, 3, 4]:
            print("\nPlease enter a valid choice only!\n")
            time.sleep(1)
            card_to_peek = -1
            
        if int(card_to_peek) in [1, 2, 3, 4]:    
            index = int(card_to_peek) - 1
            player_cards_visible[index] = player_cards[index]

    return stop_after_turn(player_cards_visible)

def swap_card(player_cards, player_cards_visible, new_card, computer_cards):
    print("You can now swap one of your cards with a card of the computer!\n")
    print(f"Here is your current deck: {player_cards_visible}")

    player_card_for_trade = -1
    computer_card_for_trade = -1

    while computer_card_for_trade == -1 or player_card_for_trade == -1:
        player_card_for_trade = input("Which card of yours would you like to trade (1, 2, 3 or 4)?\n")
        computer_card_for_trade = input("Which card of the computer do you want to trade with(1, 2, 3 or 4)?\n")

        try:
            player_index = int(player_card_for_trade) - 1
            computer_index = int(computer_card_for_trade) - 1
        except ValueError:
            print("\nPlease enter numbers only!\n")
            time.sleep(1)
            player_card_for_trade = -1
            computer_card_for_trade = -1
            continue

        if (int(player_card_for_trade) not in [1, 2, 3, 4] or int(computer_card_for_trade) not in [1, 2, 3, 4]):
            print("\nPlease enter valid choices only!\n")
            time.sleep(1)
            player_card_for_trade = -1
            computer_card_for_trade = -1
            continue

        computer_cards[computer_index], player_cards[player_index] = player_cards[player_index], computer_cards[computer_index]
        
    return stop_after_turn(player_cards_visible)
        

def players_turn(player_cards, player_cards_visible, full_deck, computer_cards):
    print(f"\nYour current cards are {player_cards_visible}\n")
    time.sleep(1)
    print("Player is picking a card...\n")
    time.sleep(1)
    new_card = full_deck.pop(random.randrange(len(full_deck)))
    print(f"You picked {new_card}!\n")

    if new_card == "Take 2":
        keep_playing = take_two(player_cards, player_cards_visible, new_card, full_deck)
        if keep_playing:
            return True
        else: 
            return False
    elif new_card == "Peek":
        keep_playing = peek_card(player_cards, player_cards_visible, new_card)
        if keep_playing:
            return True
        else: 
            return False
    elif new_card == "Swap":
        keep_playing = swap_card(player_cards, player_cards_visible, new_card, computer_cards)
        if keep_playing:
            return True
        else: 
            return False

    pick_choice = ""
    while pick_choice == "":
        pick_choice = input("Would you like to use this card or not (y or n)?\n")
        if pick_choice not in ["y", "n"]:
            print("\nPlease enter a valid choice only!\n")
            pick_choice = ""
            time.sleep(1)
    
    if pick_choice.lower() == "y":
        replace_choice = -1
        while replace_choice == -1:
            replace_choice = input("\nWhich card would you like to replace it with(1, 2, 3 or 4)?\n")
            if int(replace_choice) not in [1, 2, 3, 4]:
                print("\nPlease enter a valid choice only!\n")
                time.sleep(1)
                replace_choice = -1
        if int(replace_choice) in [1, 2, 3, 4]:
            index = int(replace_choice) - 1
            player_cards_visible[index] = new_card
            player_cards[index] = new_card

    keep_playing = stop_after_turn(player_cards_visible)
    if keep_playing:
            return True
    else: 
        return False
    
def computers_turn(computer_cards, full_deck, action_cards):
    local_computer_score = 0
    if all(card not in action_cards for card in computer_cards):
        for card in computer_cards:
            local_computer_score += int(card)
        if local_computer_score < 10:
            print("The computer will not pick a new card and ends his turns for this round!")
            time.sleep(0.5)
            return False
        else:
            local_computer_score = 0

    print("\nThe computer is currently picking a card and making his play...\n")
    time.sleep(2)
    local_index = 0
    new_card = ""
    while new_card == "" or new_card in action_cards:
        new_card = full_deck.pop(random.randrange(len(full_deck)))
    for i, card in enumerate(computer_cards):
        if card in action_cards:        
            computer_cards[i] = new_card
            print("The computer has made a play!")
            time.sleep(1)
            return True
        
    current_card = max(computer_cards)

    if int(current_card) > int(new_card):
        for card in computer_cards:
            if int(card) == int(current_card):
                computer_cards[local_index] = new_card
                print("The computer has made a play!")
                time.sleep(1)
                return True
            else:
                local_index += 1
    print("The computer has made a play!")
    time.sleep(1)
    return True

def calculate_score_player(player_cards, action_cards, full_deck):
    score = 0
    current_card_index = 0
    for card in player_cards:
        if card in action_cards:
            while card in action_cards:
                print("You have an action card in your deck")
                time.sleep(0.5)
                print(f"\nThe card '{card}' is an action card, a random card will be chosen from the deck to replace it with...\n")
                time.sleep(1)
                card = full_deck.pop(random.randrange(len(full_deck)))
                print(f"\nYou picked {card}!\n")
                time.sleep(1)
        player_cards[current_card_index] = card
        score += int(card)
        current_card_index += 1
    return score

def calculate_score_computer(computer_cards, action_cards, full_deck):
    score = 0
    current_card_index = 0
    for card in computer_cards:
        if card in action_cards:
            while card in action_cards:
                card = full_deck.pop(random.randrange(len(full_deck)))
                time.sleep(1)
        computer_cards[current_card_index] = card
        score += int(card)
        current_card_index += 1
    return score

def main():
    round = 1
    round_alive_player = True
    round_alive_computer = True
    round_alive = True
    player_total = 0
    computer_total = 0

    print("------Rat a Tat Cat------")
    print("Play with a deck of 4 cards and try to get the lowest possible cards each round!")
    print("The player with the lowest score after 6 rounds wins!\n\n")
    time.sleep(2)

    while round <= 6:
        while round_alive:
            computer_cards = []
            player_cards = []
            player_cards_visible = []
            full_deck = []
            zero_through_eight_cards = ([0, 1, 2, 3, 4, 5, 6, 7, 8] * 4)
            nines_cards = ([9] * 9)
            action_cards = (["Swap", "Peek", "Take 2"] * 3)
            full_deck = zero_through_eight_cards + nines_cards + action_cards
            random.shuffle(full_deck)

            for _ in range(4):
                card = full_deck.pop(random.randrange(len(full_deck)))
                player_cards.append(card)
                card = full_deck.pop(random.randrange(len(full_deck)))
                computer_cards.append(card)
            
            player_cards_visible = player_cards.copy()
            player_cards_visible[1:3] = ["_", "_"]
            
            while round_alive_player and round_alive_computer:
                round_alive_player = players_turn(player_cards, player_cards_visible, full_deck, computer_cards)
                round_alive_computer = computers_turn(computer_cards, full_deck, action_cards)
        
            player_score = calculate_score_player(player_cards, action_cards, full_deck)
            computer_score = calculate_score_computer(computer_cards, action_cards, full_deck)

            player_total += player_score
            computer_total += computer_score
            print("-----------------------------\n")
            print(f"Your cards for round {round} were {player_cards}")
            print(f"Your score for round {round} is {player_score}")
            print(f"Player's total score so far: {player_total}\n")
            print(f"The computer's cards for round {round} were {computer_cards}")
            print(f"The computer's for round {round} is {computer_score}")
            print(f"Computer's total score so far: {computer_total}\n")
            print("-----------------------------\n")
            time.sleep(1)
            round_alive = False

        round += 1
        round_alive = True
        round_alive_player = True
        round_alive_computer = True
    
    print("---------FINAL SCORE---------\n\n")
    print(f"Player's score: {player_total}")
    print(f"Computer score: {computer_total}")
    if player_total < computer_total:
        print("The winner is the player!\n")
    if player_total > computer_total:
        print("The winner is the computer!\n")
    if player_total == computer_total:
        print("It's a draw! You both have the same score!\n")
    time.sleep(1)

    play_again = input("Would you like to play again(y to play again)?\n")
    if play_again == "y":
        main()


if __name__ == "__main__":
    main()