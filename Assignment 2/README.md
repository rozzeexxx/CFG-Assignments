# Cozy Pokemon Evolve game

## Description
This project is written in Python and lets the user choose between 3 starter Pokemon **(Snivy, Tepig and Oshawott)**. The aim is to evolve their Pokemon to the maximum evolution.

### How to evolve
They can evolve through playing and feeding which add experience to the XP bar. It uses a day counter so after completing an activity the user will rest for the night and can choose an activity the next day. Once the XP bar has met a certain threshold, depending on the user's luck the Pokemon will evolve, *if not* they will have to try again after the next activity.

**After successfully evolving the Pokemon to the last evolution, the programme will end.**

## Requirements
imports needed:
random
requests - this will need to be installed in the terminal using pip install requests
pprint - this is used to store the json response in a file in a nice readable format

API used to retrieve Pokemon evolution data- 'Pokéapi' - https://pokeapi.co/ No API key needed!

