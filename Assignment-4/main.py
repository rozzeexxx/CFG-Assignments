"""Assignment 4:
Creating a crafting potion system which uses Python as the client and creating APIs with flask.
"""

import requests
from tabulate import tabulate

""" This is my main client loop, they can perform actions like show recipes, show inventory, craft """
print("Welcome adventurer!\nYou look like you could use some potions for your journey...\nHere, take these items from my satchel.")
print("Go and check your inventory. I have 3 recipes for you, make as many as you can on my alchemy table!")
print("It's a dangerous world out there with those dragons.\nYou know, I used to be an adventurer like you. Then I took an arrow to the knee.")
print("Stock up and take care of yourself adventurer.")

# For these requests I'm using the raise_for_status() adapted from geeksforgeeks.org

def show_recipes():
    """ This shows all recipes """
    try:
        recipes = requests.get("http://127.0.0.1:5000/api/1/recipes")
        recipes.raise_for_status()
        recipes = recipes.json()
        # I wanted to print this out in nice format. Adapted from pypi.org the tabulate method.
        # I used list comprehension to get my rows in a table list
        table = [[row[1].title(), row[5].title(), row[6], row[8]] for row in recipes]
        print(tabulate(table, headers = ["Recipe", "Ingredient", "Quantity", "Your quantity"]))
    except requests.exceptions.HTTPError as error:
        print(f"This request hit a HTTP error: {error}")
    except requests.exceptions.RequestException as error:
        print(f"There was a request error: {error}")

def show_inventory():
    """ This shows user's inventory """
    try:
        inventory = requests.get("http://127.0.0.1:5000/api/1/inventory")
        inventory.raise_for_status()
        inventory = inventory.json()
        table = [[row[0].title(), row[1]] for row in inventory]
        print(tabulate(table, headers = ["Item", "Your quantity"]))
    except requests.exceptions.HTTPError as error:
        print(f"This request hit a HTTP error: {error}")
    except requests.exceptions.RequestException as error:
        print(f"There was a request error: {error}")

def craft(potion):
    """ This finds the recipe_id of the chosen potion to send to the endpoint and craft the potion if successful """
    try:
        recipes = requests.get("http://127.0.0.1:5000/api/1/recipes")
        recipes.raise_for_status()
        recipes = recipes.json()
        recipe_id = None
        for row in recipes:
            if row[1] == potion:
                recipe_id = row[0]
                break
        if recipe_id == None:
            print("No recipe was found")
            return
        else:
            try:
                results = requests.post(f"http://127.0.0.1:5000/api/craft/1/{recipe_id}")
                results.raise_for_status()
                return results.json()
            except requests.exceptions.HTTPError as error:
                print(f"This request hit a HTTP error: {error}")
            except requests.exceptions.RequestException as error:
                print(f"There was a request error: {error}")
    except requests.exceptions.HTTPError as error:
        print(f"This request hit a HTTP error: {error}")
    except requests.exceptions.RequestException as error:
        print(f"There was a request error: {error}")

while True:
    action = input("What would you like to do?\nSee recipes, open inventory, craft, or leave: ").strip().lower()

    if action == "see recipes":
        show_recipes()

    elif action == "open inventory":
        show_inventory()

    elif action == "craft":
        potion = input("What potion do you want to craft?: ").strip().lower()
        print(craft(potion))

    elif action == "leave":
        print("May the Divines smile on you.")
        break

    else:
        print("That is not an action you can perform.")