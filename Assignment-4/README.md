# Potion Crafting Game

## Description
This project is written in Python with APIs created using Flask, and database MySQL integrated.

You're an adventurer who happened to stumble across an ex-adventurer's house. They give you ingredients from their satchel and a few handy recipes for potions that you can craft and use on your journey.

### How to set up your database
Firstly in a **.env file** enter the following details:
```
DB_HOST=localhost
DB_USER=root
DB_PASS=(Your password)
DB_NAME=crafting
```

Your config file knows to get your sensitive credentials from this file

In **config.py**
Under `if __name__ == "__main__":`
Run `create_db()`.
Once database is created you can uncomment out the database key in **config.py**, comment out `create_db()`, and uncomment the rest.

Now your database is set up with tables filled in

### Running the game

Run the game and type:

**see recipes**: This will show you all the potion recipes available and the items needed against the items you have.

**show inventory**: This will show you all the items in your inventory and quantities.

**craft**: This will ask you which potion you want to craft, and will add it to your inventory if successful, and let you know if not.

**leave**: This will exit the game.

## Requirements
*Adapted from github.com*
These are listed in requirements.txt

Run `pip install -r requirements.txt` to install them
