"""db_utils.py file to set up the server with database, tables, and endpoints logic

Tables:
user
inventory
items
recipes table
recipe_ingredients"""

import mysql.connector

from config import db_connection

""" Database set up and functions """

TABLES =        {"user": """
                CREATE TABLE IF NOT EXISTS user (
                    user_id INT AUTO_INCREMENT PRIMARY KEY,
                    username VARCHAR(25) NOT NULL
                    )""",
                "items": """
                CREATE TABLE IF NOT EXISTS items (
                    item_id INT AUTO_INCREMENT PRIMARY KEY,
                    item_name VARCHAR(25) NOT NULL,
                    category VARCHAR(25) NOT NULL
                    )""",
                "inventory": """
                CREATE TABLE IF NOT EXISTS inventory (
                    user_id INT NOT NULL,
                    item_id INT NOT NULL,
                    quantity INT NOT NULL,
                    CHECK (quantity >= 0),
                    PRIMARY KEY (user_id, item_id),
                    FOREIGN KEY (user_id) REFERENCES user(user_id),
                    FOREIGN KEY (item_id) REFERENCES items(item_id)
                )""",
                "recipes": """
                    CREATE TABLE IF NOT EXISTS recipes (
                    recipe_id INT AUTO_INCREMENT PRIMARY KEY,
                    recipe_name VARCHAR(25) NOT NULL,
                    crafted_item_id INT NOT NULL,
                    category VARCHAR(25) NOT NULL,
                    quantity_returned INT NOT NULL,
                    CHECK (quantity_returned > 0),
                    FOREIGN KEY (crafted_item_id) REFERENCES items(item_id)
                )""",
                "recipe_ingredients": """
                    CREATE TABLE IF NOT EXISTS recipe_ingredients (
                    recipe_id INT NOT NULL,
                    item_id INT NOT NULL,
                    quantity_required INT NOT NULL,
                    CHECK (quantity_required > 0),
                    PRIMARY KEY (recipe_id, item_id),
                    FOREIGN KEY (recipe_id) REFERENCES recipes(recipe_id),
                    FOREIGN KEY (item_id) REFERENCES items(item_id)
                )"""
            }
# I needed to create a composite primary key for user_id and item_id in the inventory table to ensure the combination is unique
# There can only be one row for each user and item_id combo
# I had to do the same for the recipe_ingredients table, because there should only be one row for each recipe_id and item_id combo

user_insert = [('adventurer',)]

items_insert = [
    ('blue mountain flower', 'ingredient'),
    ('wheat', 'ingredient'),
    ('lavender', 'ingredient'),
    ('briar heart', 'ingredient'),
    ('ectoplasm', 'ingredient'),
    ('elvish ears', 'ingredient'),
    ('bear claws', 'ingredient'),
    ('charred skeever hide', 'ingredient'),
    ('eye of sabre cat', 'ingredient'),
    ('health potion', 'potion'),
    ('mana potion', 'potion'),
    ('stamina potion', 'potion')
]

# My potion recipes
recipes_insert = [
    ('health potion', 10, 'potion', 1),
    ('mana potion', 11, 'potion', 1),
    ('stamina potion', 12, 'potion', 1)
]

recipe_ingredients_insert = [
    (1, 1, 1),  # Health potion - BMF x1
    (1, 2, 1),  # Health potion - W x1
    (1, 3, 1),  # Health potion - L x1
    (2, 4, 1),  # Mana potion - BH x1
    (2, 5, 1),  # Mana potion - E x1
    (2, 6, 1),  # Mana potion - EE x1
    (3, 7, 1),  # Stamina potion - BC x1
    (3, 8, 1),  # Stamina potion - CSH x1
    (3, 9, 1)   # Stamina potion - EOSC x1
]

# inventory (i stars with 2 of each):
inventory_insert = [
    (1, 1, 2),  # BMF x2
    (1, 2, 2),  # W x2
    (1, 3, 2),  # L x2
    (1, 4, 2),  # BH x2
    (1, 5, 2),  # E x2
    (1, 6, 2),  # EE x2
    (1, 7, 2),  # BC x2
    (1, 8, 2),  # CSH x2
    (1, 9, 2)   # EOSC x2
]

def fetch_query(query, parameter = None):
    """ This is a reusable function for fetch queries that return results
    It handles opening/closing connection & cursor, and connection exception"""
    try:
        with db_connection() as db:
            with db.cursor() as cursor:
                print("Connection Established")
                # Create database
                cursor.execute(query, parameter)
                results = cursor.fetchall()
                return results
    except mysql.connector.Error as error:
        print(f"Connection not established: {error}")
        return
    except Exception as error:
        print(f"Something went wrong: {error}")
        return

def modify_query(query, parameter = None):
    """ This is a reusable function for modification queries that don't return results
    It handles opening/closing connection & cursor, and connection exception"""
    try:
        with db_connection() as db:
            with db.cursor() as cursor:
                print("Connection Established")
                # if condition here to run cursor.execute where parameter is none
                if parameter == None:
                    cursor.execute(query)
                else:
                    cursor.executemany(query, parameter)
                db.commit()
    except mysql.connector.Error as error:
        print(f"Connection not established: {error}")
        return
    except Exception as error:
        print(f"Something went wrong: {error}")
        return

def create_db():
    """ Creates the crafting database"""
    modify_query("CREATE DATABASE crafting;")
    print("Database crafting created")

def create_tables():
    for table_name, query in TABLES.items():
        modify_query(query)
        print(f"Table {table_name} is created")

def insert_record(data, table):
    """ Inserts data into specified table """
    if table == "inventory":
        query = """
                INSERT INTO inventory
                (user_id, item_id, quantity)
                VALUES (%s, %s, %s)
                """
    elif table == "user":
        query = """
                INSERT INTO user
                (username)
                VALUES (%s)
                """       
    elif table == "recipes":
        query = """
                INSERT INTO recipes
                (recipe_name, crafted_item_id, category, quantity_returned)
                VALUES (%s, %s, %s, %s)
                """
    elif table == "recipe_ingredients":
        query = """
                INSERT INTO recipe_ingredients
                (recipe_id, item_id, quantity_required)
                VALUES (%s, %s, %s)
                """
    elif table == "items":
        query = """
                INSERT INTO items
                (item_name, category)
                VALUES (%s, %s)
                """
    else:
        print(f"Table {table} does not exist")
        return
    modify_query(query, data)
    print(f"Inserted into {table}.")

def get_inventory_or_recipes(table_name, user_id):
    """ Shows all items in the inventory with quantities
     OR shows all recipes in game against user's items. """
    if table_name == 'inventory':
        query = """
                SELECT item_name as Item,
                quantity as Quantity
                FROM inventory as inv INNER JOIN items USING (item_id)
                WHERE user_id = %s 
                """
        return fetch_query(query, (user_id,))
    elif table_name == 'recipes':
        query = """
                SELECT r.recipe_id, r.recipe_name, r.crafted_item_id, r.category, r.quantity_returned, i.item_name, ri.quantity_required, ri.item_id, inv.quantity
                FROM recipes as r LEFT JOIN recipe_ingredients as ri USING (recipe_id)
                LEFT JOIN items as i USING (item_id)
                LEFT JOIN inventory as inv ON i.item_id = inv.item_id AND inv.user_id = %s
                """
        # Adapted from mysql manual
        # I had to use ON rather than USING & WHERE here because this left join is meant to show all recipes regardless of whether user has ingredients
        return fetch_query(query, (user_id,))
    else:
        print(f"There is no table named {table_name}")
        return

def can_craft(recipe_id, user_id):
    """ This compares the items needed in the chosen recipe against user's inventory and returns True if all the items are present. """
    all_recipes = get_inventory_or_recipes('recipes', user_id)
    chosen_recipe = []
    items = []
    for row in all_recipes:
        if row[0] == recipe_id:

            recipe_name = row[1]
            crafted_item_id = row[2]
            quantity_returned = row[4]
            quantity_needed = row[6]
            item_id = row[7]
            user_quantity = row[8]
        
            items.append((item_id, quantity_needed))
            if user_quantity >= quantity_needed:
                chosen_recipe.append(True)
            else:
                chosen_recipe.append(False)
    # This returns false if an item (or more) is missing from the required quantity
    # And if chosen_recipe is empty meaning no recipe found
    if False in chosen_recipe or not chosen_recipe:
        return False
    else:
        return items, crafted_item_id, quantity_returned, recipe_name

def reduce_quantity(user_id, items):
    """ This reduces the quantity in user's inventory when they craft a recipe """
    query = """
            UPDATE inventory
            SET quantity = quantity - %s
            WHERE user_id = %s AND item_id = %s
            """
    parameters = []
    for item_id, quantity in items:
        parameters.append((quantity, user_id, item_id))
    modify_query(query, parameters)

def add_item(user_id, item_id, quantity):
    """ After crafting an item, this adds it to the inventory """
    query = """
            INSERT INTO inventory
            (user_id, item_id, quantity)
            VALUES (%s, %s, %s)
            ON DUPLICATE KEY UPDATE quantity = quantity + %s"""
    # Adapted from mysql manual
    # I used ON DUPLICATE KEY UPDATE here, because rather than creating another entry for an existing item i want it to update.
    # modify_query(query, [(user_id, item_id, quantity, quantity)])
    try:
        with db_connection() as db:
            with db.cursor() as cursor:
                cursor.execute(query, (user_id, item_id, quantity, quantity))
                db.commit()
    except mysql.connector.Error as error:
        print(f"Something went wrong adding item to database: {error}")
        


if __name__ == "__main__":
    create_db()
    # uncomment these and comment out create_db() once it's created, then in your config file uncomment the database key
    # create_tables()
    # insert_record(user_insert, 'user')
    # insert_record(items_insert, 'items')
    # print(fetch_query("SELECT item_id, item_name FROM items"))
    # insert_record(recipes_insert, 'recipes')
    # insert_record(recipe_ingredients_insert, 'recipe_ingredients')
    # insert_record(inventory_insert, 'inventory')