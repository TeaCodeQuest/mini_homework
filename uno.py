import random

# create dictionnaries for each card
colors = ["red", "yellow", "green", "blue"]
values = list(range(10))

# Generate dictionaries for all number cards
cards = []
for color in colors:
    for value in values:
        card = {
            "name": f"{color} {value}",
            "color": color,
            "value": value
        }
        cards.append(card)
        
cards.append({"name":"+2", "color":"white", "value":2})
cards.append({"name":"+4", "color":"white", "value":4})

# Print the generated dictionaries
# for card in cards:
    # print(card)
    
# Generate a starting hand for the player
player_hand = random.sample(cards, 5)

# Generate a hand for the AI player
ai_hand = random.sample(cards, 5)

# Randomly select a card for the center of the table
center_card = random.choice(cards)

# Some functions 'cuz I don't wanna start with modules on this PC:
def print_cards(player_hand, center_card, ai_hand):
    # Print the names of the cards in the player's starting hand
    print("Your current hand:")
    for card in player_hand:
        print(card["name"])

    # Print the center card
    print("\nCenter card on the table:")
    print(center_card["name"])
    
    print("\nEnemy Hand:")
    print(len(ai_hand))
    
def card_matches_rules(turnstatus, chosen_card, player_hand, center_card, ai_hand, cards):
    # Compare the chosen card with the center card
    if chosen_card["color"] == center_card["color"] or chosen_card["value"] == center_card["value"]:
        print("Match! Removing the chosen card from your hand.")
        player_hand.remove(chosen_card)
        center_card = chosen_card
        turnstatus = "enemy"
    elif chosen_card["name"] == "+2":
        print("The enemy draws 2 cards.")
        center_card = random.choice(cards)
        new_cards = random.choices(cards, k=2)
        ai_hand.extend(new_cards)
        player_hand.remove(chosen_card)
        turnstatus = "enemy"
    elif chosen_card["name"] == "+4":
        print("The enemy draws 4 cards.")
        center_card = random.choice(cards)
        new_cards = random.choices(cards, k=4)
        ai_hand.extend(new_cards)
        player_hand.remove(chosen_card)
        turnstatus = "enemy"
    else:
        print("Card needs to match color or value.")
    return turnstatus, player_hand, center_card, ai_hand

def card_in_hand(turnstatus, player_choice, player_hand, center_card, ai_hand, cards):
    # Check if the chosen_card_name matches any card's name in the player's hand
    chosen_card = None
    for card in player_hand:
        if card["name"][0] == player_choice[0] and card["name"][-1] == player_choice[-1]:
            chosen_card = card
            break
    if chosen_card:
        print("You chose:", chosen_card["name"])
        turnstatus, player_hand, center_card, ai_hand = card_matches_rules(turnstatus, chosen_card, player_hand, center_card, ai_hand, cards)
    else:
        print("Invalid choice.")
    return turnstatus, player_hand, ai_hand, cards, center_card
    
def draw_card(turnstatus, player_hand, ai_hand, cards):
    # Get a random card from the cards list
    new_card = random.choice(cards)
    
    # Add the new card to the appropriate hand
    if turnstatus == "player":
        player_hand.append(new_card)
        print("You drew:", new_card["name"])
    else:
        ai_hand.append(new_card)
        print("AI player drew a card.")
    return player_hand, ai_hand

def player_turn(turnstatus, player_hand, ai_hand, cards, center_card):
    while turnstatus == "player":
        player_choice = input("Which card do you want to play? Example: 'blue 4', 'b 4' or 'draw' if you can't play a card. ").lower()
        if player_choice == "draw":
            player_hand, ai_hand = draw_card(turnstatus, player_hand, ai_hand, cards)
            turnstatus = "enemy"
        else:
            turnstatus, player_hand, ai_hand, cards, center_card = card_in_hand(turnstatus, player_choice, player_hand, center_card, ai_hand, cards)
    return turnstatus, player_hand, ai_hand, cards, center_card
    
def enemy_turn(ai_hand, cards, center_card, player_hand):
    matching_card = None
    for card in ai_hand:
        if card["color"] == center_card["color"] or card["value"] == center_card["value"]:
            matching_card = card
            break
        elif card["name"] == "+2" or card["name"] == "+4":
            matching_card = card
            break
    if matching_card:
        print("AI player matched a card:", matching_card["name"])
        if card["name"] == "+2":
            print("You draw 2 cards.")
            center_card = random.choice(cards)
            new_cards = random.choices(cards, k=2)
            player_hand.extend(new_cards)
        elif card["name"] == "+4":
            print("You draw 4 cards.")
            center_card = random.choice(cards)
            new_cards = random.choices(cards, k=4)
            player_hand.extend(new_cards)
        else:
            center_card = matching_card
        ai_hand.remove(matching_card)
    else:
        new_card = random.choice(cards)
        ai_hand.append(new_card)
        print("AI player drew a card.")
    return ai_hand, cards, center_card, "player", player_hand

def check_hand_size(player_hand, ai_hand):
    if len(player_hand) == 0:
        print("Victory!")
        return 2
    elif len(ai_hand) == 0:
        print("Loss!")
        return 2
    else:
        return 1 

# While loop for playing the game
playstatus = 1
turnstatus = "player"

while playstatus == 1:
    print("")
    print_cards(player_hand, center_card, ai_hand)
    print("")
    if turnstatus == "player":
        turnstatus, player_hand, ai_hand, cards, center_card = player_turn(turnstatus, player_hand, ai_hand, cards, center_card)
    else:
        ai_hand, cards, center_card, turnstatus, player_hand = enemy_turn(ai_hand, cards, center_card, player_hand)
    print("- - -")
    playstatus = check_hand_size(player_hand, ai_hand)
    print("- - -")
    
        

