import sqlite3
from creating_new_fiend import *

farm_db_conn = sqlite3.connect("database/farm_database.db")
farm_db_cursor = farm_db_conn.cursor()

cows_list = funktion_cow()
farm_db_cursor.executemany('INSERT INTO cow(name, birth_date, vacctination, number_paddock, weight, code) VALUES(?, ?, ?, ?, ?, ?)', cows_list)

farm_db_conn.commit()
farm_db_conn.close()