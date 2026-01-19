def use_database(cursor, db_name):
    cursor.execute(f"USE {db_name}")
