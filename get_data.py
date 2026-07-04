import sqlite3

def get_cow_data():
    farm_db_conn = sqlite3.connect("database/farm_database.db")
    farm_db_cursor = farm_db_conn.cursor()

    farm_db_cursor.execute('SELECT * FROM cow')

    data_from_db = farm_db_cursor.fetchall()

    farm_db_conn.close()

    print("Данные успешно полученны")
    return data_from_db