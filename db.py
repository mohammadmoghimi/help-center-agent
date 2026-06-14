import pymysql


def get_connection():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="",
        database="support_agent"
    )


def load_apis():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "SELECT api_name, description FROM functionalities"
    )

    data = cur.fetchall()
    conn.close()

    return data