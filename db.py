import pymysql

DB = {
    "host": "localhost",
    "port": 3306,
    "user": "root",
    "password": "2",
    "database": "demo_exam",
    "charset": "utf8mb4",
    "cursorclass": pymysql.cursors.DictCursor
}

def connect():
    return pymysql.connect(**DB)

def all(sql, params=()):
    with connect() as conn, conn.cursor() as cur:
        cur.execute(sql, params)
        return cur.fetchall()

def one(sql, params=()):
    with connect() as conn, conn.cursor() as cur:
        cur.execute(sql, params)
        return cur.fetchone()

def run(sql, params=()):
    with connect() as conn, conn.cursor() as cur:
        cur.execute(sql, params)
        conn.commit()