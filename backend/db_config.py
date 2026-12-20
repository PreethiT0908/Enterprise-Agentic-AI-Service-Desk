from database.db import engine


def get_db_connection():
    return engine.raw_connection()