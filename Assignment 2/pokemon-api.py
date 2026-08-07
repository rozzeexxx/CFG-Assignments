"""This project will let the user choose from a set few starter pokemon.
They will be able to choose from a few activities during the day before they rest for the night.
They can play with it, or feed it berries.
These activites build XP in their XP bar, once full the player can evolve their pokemon. If lucky, the player can get the item required to evolve."""

# Modules needed
import random
import json
import requests

# Introduction and pokemon assignment
starter_pokemon = ["Snivy", "Tepig", "Oshawott"]
print("Welcome! ... Who are you again?")
player_name = input("My name is ")
print(f"Nice thanks, sorry {player_name.title()} it's been a long day. I've just got in a few new beautiful babies that need a home. Interested?")
print("These are the crazies, who would you like to take home?")
player_pokemon = input("Snivy, Tepig and Oshawott: ")
if player_pokemon.title() not in starter_pokemon:
    player_pokemon = input("That is not one of the options, can you try again? ")
print(f"Great choice, you will have a great time with {player_pokemon.title()}. They're a loveable one, make sure to play with them and feed them lots to evolve them quick.")

player_pokemon = player_pokemon.lower()

# I will need a function that uses the API to call a pokemon evolution stage, abilities, and item required for evolution

# This function calls data on a named pokemon
def fetch_pokemon_evolution(player_pokemon):
    url = f"https://pokeapi.co/api/v2/pokemon-species/{player_pokemon}/"
    response = requests.get(url)
    # Check if request was a success and convert to json
    if response.status_code == 200:
        pokemon_data = response.json()
        # Get the evolution chain url from this species endpoint
        evolution_url = pokemon_data["evolution_chain"]["url"]
        evolution_response = requests.get(evolution_url)
        if evolution_response.status_code == 200:
            return evolution_response.json()
        else:
            print(f"Failed to retrieve data {evolution_response.status_code}")
    else:
        print(f"Failed to retrieve data {response.status_code}")

# This function uses the data from the previous function and puts just the evolution stages into a list
def list_evolutions(player_pokemon):
    pokemon_evolution = fetch_pokemon_evolution(player_pokemon)
    #To get the whole list of pokemon evolution, I need to access the nested dictionary using a loop
    evolution_list = []
    #I needed to create a position variable that I can increase to get to the next evolution in the loop.
    position = pokemon_evolution["chain"]
    while True:
        evolution_list.append(position["species"]["name"])
        #If statement here to make sure the loop breaks when there is no more evolutions
        if not position["evolves_to"]:
            break
        #This makes sure the position is now the next evolution, so when the loop repeats the next evolution is added to the list.
        position = position["evolves_to"][0]
    return evolution_list

# Day counter and experience bar variable
DAY = 1
XP = 0

# Calls the function to retrieve and store the list of evolutions for user's chosen pokemon
list_of_evolutions = list_evolutions(player_pokemon)
# Evolution stage starts off at 0, the first one in the list
EVOLUTION_STAGE = 0
# can_evolve set to False to begin with as XP is at 0.
can_evolve = False

# A function that randomly chooses whether user is lucky or not, and returns the result
def luck():
    luck_values = ["not lucky", "lucky"]
    user_luck = random.choice(luck_values)
    return user_luck

# A function that takes the values set previously and sets conditions for when the pokemon is ready to evolve.
# If it can evolve, it calls the luck function to decide if the user is lucky and if so evolves and renames the pokemon with the next evolution stage.
def experience_bar():
    global XP
    global EVOLUTION_STAGE
    global can_evolve
    global player_pokemon
    if EVOLUTION_STAGE == 0:
        if XP >= 10:
            can_evolve = True
    elif EVOLUTION_STAGE == 1:
        if XP >= 15:
            can_evolve = True
    else:
        print(f"{player_pokemon} is fully evolved.")
        can_evolve = False

    if can_evolve:
        print(f"{player_pokemon.title()} is ready to evolve! Are you lucky?\n...")
        if luck() == "lucky":
            print("Lucky!")
            EVOLUTION_STAGE += 1
            player_pokemon = list_of_evolutions[EVOLUTION_STAGE]
            print(f"Your pokemon has evolved to {player_pokemon.title()}!")
            # then reassign player_pokemon to next evolution stage name.
        else:
            print("Unlucky. Maybe next time.")

        


def playing():
    """Player plays with their pokemon, this adds experience to XP."""
    global XP
    print(f"You play with {player_pokemon.title()}. {player_pokemon.title()} feels happy and strong.")
    XP += 5
    experience_bar()

def feeding():
    global XP
    """Player can feed their pokemon berries, and a small amount of experience is added."""
    print(f"You've fed {player_pokemon.title()} a berry. They are satisfied and full.")
    XP += 4
    experience_bar()

def resting():
    """This will increase the day by 1."""
    global DAY
    DAY += 1


# main loop
while True:
    print(f"Day {DAY}")
    activity = input(f"What would you like to do with {player_pokemon.title()} today? \nPlay, Feed, Rest or Quit: ").strip().lower()

    if activity == "play":
        playing()

    elif activity == "feed":
        feeding()

    elif activity == "rest":
        resting()

    elif activity == "quit":
        print("Good bye for now, your progress will not be saved.")
        break

    else:
        print("Have another think.")