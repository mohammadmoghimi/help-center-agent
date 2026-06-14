import pymysql
from config import *

def get_connection():

    return pymysql.connect(
        host=MYSQL_HOST,
        user=MYSQL_USER,
        password=MYSQL_PASSWORD,
        database=MYSQL_DB
    )


def get_all_functionalities():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
        SELECT api_name, description
        FROM functionalities
    """)

    rows = cursor.fetchall()

    conn.close()

    return rows