"""This project will let the user choose from a set few starter pokemon.
They will be able to choose from one activity during the day before they rest for the night. They can play with it, or feed it berries.
These activites build XP in their XP bar, once full the player can evolve their pokemon. If lucky, the pokemon can evolve."""

# Modules needed, random is built in but requests will need to be installed in the terminal using 'pip install requests'
import random
import requests
import pprint

# Introduction and pokemon assignment
starter_pokemon = ["Snivy", "Tepig", "Oshawott"]
print("Welcome! ... Who are you again?")
player_name = input("\nMy name is ")
# Making sure player enters a valid name
while not player_name.isalpha():
    print("\nYour name should only contain letters.")
    player_name = input("\nMy name is ")

# String slicing
sliced_name = player_name[:2]
print(f"\nNice thanks {sliced_name.title()}... sorry, {player_name.title()}. It's been a long day. I've just got in a few new beautiful babies that need a home. Interested?\n")
print("These are the crazies, who would you like to take home?\n")
player_pokemon = input("Snivy, Tepig and Oshawott: ")
# Making sure player picks a valid pokemon
while player_pokemon.title() not in starter_pokemon:
    player_pokemon = input("\nThat is not one of the options, can you try again? ")
print(f"\nGreat choice, you will have a great time with {player_pokemon.title()}. They're a loveable one, make sure to play with them and feed them lots to evolve them quick.")

player_pokemon = player_pokemon.lower()

#Created my own exception for a bad response request when calling API
class BadRequest(Exception):
    pass

# This function calls data on a named pokemon, if the api call has a bad response code it will loop to try again
def fetch_pokemon_evolution(player_pokemon):
    while True:
        try:
            url = f"https://pokeapi.co/api/v2/pokemon-species/{player_pokemon}/"
            response = requests.get(url)
            # Check if request was a success and convert to json, if not a success it will print an error message and try again until it's successful.
            # Adapted from BroCode. Youtube - Request API data using Python in 8 minutes!
            if not response.status_code == 200:
                # Adapted from revised code during CFG practise
                raise BadRequest(f"Failed to retrieve data {response.status_code}, will retry.")
        except BadRequest as error:
            print(error)

        else:
            with open("pokemon-species.txt", "w") as file:
                #using pprint.pformat to format the json in readable format as a string to store in a file
                file.write(pprint.pformat(response.json()))
            pokemon_data = response.json()
            # Get the evolution chain url from this species endpoint
            evolution_url = pokemon_data["evolution_chain"]["url"]
            while True:
                try:
                    evolution_response = requests.get(evolution_url)
                    if not evolution_response.status_code == 200:
                        raise BadRequest(f"Failed to retrieve data {evolution_response.status_code}, will retry.")
                except BadRequest as error:
                    print(error)
                else:
                    with open("pokemon-evolution.txt", "w") as file:
                        file.write(pprint.pformat(evolution_response.json()))
                    return evolution_response.json()
                    
            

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
        #This makes sure the position is now pointing to the next evolution, so when the loop repeats the next evolution is added to the list.
        #"evolves_to" is a list and within this list contains the next chain of evolution, so to get to the next evolution I used [0].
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
        if XP >= 15:
            can_evolve = True
    elif EVOLUTION_STAGE == 1:
        if XP >= 30:
            can_evolve = True
    else:
        print(f"\n{player_pokemon.title()} is fully evolved.\n")
        can_evolve = False

    if can_evolve:
        print(f"\n{player_pokemon.title()} is ready to evolve! Are you lucky?\n...")
        if luck() == "lucky":
            print("Lucky!")
            EVOLUTION_STAGE += 1
            player_pokemon = list_of_evolutions[EVOLUTION_STAGE]
            XP = 0
            can_evolve = False
            print(f"Your pokemon has evolved to {player_pokemon.title()}!")
            # then reassign player_pokemon to next evolution stage name, resets XP bar to 0, and reassigns can_evolve to False
        else:
            print("Unlucky. Maybe next time.")

def playing():
    """Player plays with their pokemon, this adds experience to XP."""
    global XP
    print(f"\nYou play with {player_pokemon.title()}. {player_pokemon.title()} feels happy and strong.")
    XP += 5
    experience_bar()

def feeding():
    global XP
    """Player can feed their pokemon berries, and a small amount of experience is added."""
    print(f"\nYou've fed {player_pokemon.title()} a berry. They are satisfied and full.")
    XP += 4
    experience_bar()

def resting():
    """This will increase the day by 1."""
    print(f"\nYou and {player_pokemon.title()} snooze until the next day.")
    global DAY
    DAY += 1


# main loop
while True:

    #I need to create a condition if the player_pokemon is on the last stage of evolution it should exit this game loop.
    last_evolution = list_of_evolutions[-1]
    if player_pokemon == last_evolution:
        print(f"\nWell done {player_name.title()}, you have successfully evolved your pokemon! {player_pokemon.title()} has grown quickly in your reliable hands\n")
        break

    print(f"\nDay {DAY}\n")
    activity = input(f"What would you like to do with {player_pokemon.title()} today? \n\nPlay, Feed, Rest or Quit: ").strip().lower()

    if activity == "play":
        playing()
        print(f"\n{player_pokemon.title()} feels tired after playing.")
        resting()

    elif activity == "feed":
        feeding()
        print(f"\n{player_pokemon.title()} feels sleepy after eating.")
        resting()

    elif activity == "rest":
        print("\nYou and your pokemon decide you're too sleepy to do anything today.")
        resting()

    elif activity == "quit":
        print("\nGood bye for now, your progress will not be saved.\n")
        break

    else:
        print("\nHave another think.\n")