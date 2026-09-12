"""db_utils.py file to set up the server with database, tables, and endpoints logic

Tables:
user
inventory
items
recipes table with recipe_id, recipe_name, category, quantity_returned
recipe_ingredients"""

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
    except Exception as error:
        print(f"Connection not established: {error}")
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
    except Exception as error:
        print(f"Connection not established: {error}")
        return

def create_db():
    """ Creates the crafting database"""
    modify_query("CREATE DATABASE crafting;")
    print("Database crafting created")

def use_db():
    """ Selects the database to interact with it """
    modify_query("USE crafting;")
    print("crafting database selected")

def create_tables():
    for table_name, query in TABLES.items():
        modify_query(query)
        print(f"Table {table_name} is created")

def insert_record(data):
    """ Inserts data into specified table """
    query = """
            INSERT INTO inventory
            (user_id, item_id, quantity)
            VALUES (%s, %s, %s)
            """
    modify_query(query, data)
    print(f"Inserted into inventory.")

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
        return fetch_query(query)
    elif table_name == 'recipes':
        query = """
                SELECT *
                FROM recipes as r LEFT JOIN recipe_ingredients as ri USING (recipe_id)
                LEFT JOIN items as i USING (item_id)
                LEFT JOIN inventory as inv ON i.item_id = inv.item_id = %s
                """
        # I had to use ON rather than USING here because this left join is meant to show all recipes regardless of whether user has ingredients.
        return fetch_query(query)
    else:
        print(f"There is no table named {table_name}")
        return

if __name__ == "__main__":
    create_db()
    use_db()
    create_tables()