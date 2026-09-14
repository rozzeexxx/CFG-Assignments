""" Endpoints 
GET inventory - this returns all the items in the inventory
GET recipes - this returns all the recipes and items required joined with the user's items
POST craft - this will check if items exist in the inventory for the recipe, then consumes them from the inventory and adds the crafted item to the inventory.
"""
from flask import Flask, jsonify
import db_utils
import mysql.connector


app = Flask(__name__)

@app.route('/')
def home():
    return jsonify("Welcome to your potion crafting station")

@app.route('/api/<int:user_id>/inventory', methods = ["GET"])
def show_inventory(user_id):
    """ This endpoint is called which returns the user's inventory """
    try:
        results = db_utils.get_inventory_or_recipes('inventory', user_id)
        return(jsonify(results))
    except Exception as error:
        return jsonify(f"Something went wrong with showing inventory: {error}")


@app.route('/api/<int:user_id>/recipes', methods = ["GET"])
def show_recipes(user_id):
    """ This endpoint is called which returns all the recipes and user's relating items """
    try:
        results = db_utils.get_inventory_or_recipes('recipes', user_id)
        return(jsonify(results))
    except Exception as error:
        return jsonify(f"Something went wrong with showing recipes: {error}")

@app.route('/api/craft/<int:user_id>/<int:recipe_id>', methods = ["POST"])
def craft_item(user_id, recipe_id):
    """ This endpoints is called to check if the user can craft their selected recipe, and if they can it will handle
    the logic to craft it and add it to the inventory and deduct the consumed items. """
    try:
        results = db_utils.can_craft(recipe_id, user_id)
        if not results:
            return jsonify("You do not have the required items for this recipe")
        else:
            items = results[0]
            crafted_item_id = results[1]
            quantity_returned = results[2]
            recipe_name = results[3]
            db_utils.add_item(user_id, crafted_item_id, quantity_returned)
            db_utils.reduce_quantity(user_id, items)
            return jsonify(f"You've successfully crafted a {recipe_name.title()}")
    except Exception as error:
        return jsonify(f"Something went wrong with crafting: {error}")
        

if __name__ == "__main__":
    app.run(debug=True)