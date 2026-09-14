""" config file """

# configuring the bridge between python and mysql
# credentials stored in a .env file

import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

def db_connection():
    return mysql.connector.connect(
        host= os.getenv("DB_HOST"),
        port= 3306,
        user= os.getenv("DB_USER"),
        password= os.getenv("DB_PASS"),
        database = "crafting"
        # comment out database if creating for the first time
        )