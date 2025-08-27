import sqlite3
from db_config import DB_FILE
from DB import Shop_queries as q


def initialize():
    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()
    cur.execute(q.CREATE_TABLE)
    conn.commit()
    conn.close()


def insert_item(name, qty):
    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()
    cur.execute(q.INSERT_ITEM, (name, qty))
    conn.commit()
    conn.close()


def fetch_items(filter_type="all"):
    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()

    if filter_type == "purchased":
        cur.execute(q.SELECT_PURCHASED)
    elif filter_type == "not_purchased":
        cur.execute(q.SELECT_NOT_PURCHASED)
    else:
        cur.execute(q.SELECT_ALL)

    rows = cur.fetchall()
    conn.close()
    return rows


def update_status(item_id, purchased):
    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()
    cur.execute(q.UPDATE_STATUS, (purchased, item_id))
    conn.commit()
    conn.close()


def remove_item(item_id):
    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()
    cur.execute(q.DELETE_ITEM, (item_id,))
    conn.commit()
    conn.close()
