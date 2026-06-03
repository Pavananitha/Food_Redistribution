import psycopg2
from psycopg2 import pool
from config import Config
import logging

try:
    # Initialize connection pool
    db_pool = psycopg2.pool.SimpleConnectionPool(
        1,  # min connections
        20, # max connections
        host=Config.DB_HOST,
        port=Config.DB_PORT,
        dbname=Config.DB_NAME,
        user=Config.DB_USER,
        password=Config.DB_PASSWORD
    )
    if db_pool:
        print("Connection pool created successfully")
except Exception as e:
    logging.error(f"Error connecting to database: {e}")
    db_pool = None

def get_db_connection():
    if db_pool:
        return db_pool.getconn()
    return None

def release_db_connection(conn):
    if db_pool and conn:
        db_pool.putconn(conn)
