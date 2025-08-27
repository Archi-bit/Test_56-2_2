CREATE_TABLE = """
    CREATE TABLE IF NOT EXISTS shopping (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        quantity TEXT,
        purchased INTEGER DEFAULT 0
    )
"""


INSERT_ITEM = "INSERT INTO shopping (name, quantity) VALUES (?, ?)"


SELECT_ALL = "SELECT id, name, quantity, purchased FROM shopping"


SELECT_PURCHASED = "SELECT id, name, quantity, purchased FROM shopping WHERE purchased = 1"


SELECT_NOT_PURCHASED = "SELECT id, name, quantity, purchased FROM shopping WHERE purchased = 0"


UPDATE_STATUS = "UPDATE shopping SET purchased = ? WHERE id = ?"


DELETE_ITEM = "DELETE FROM shopping WHERE id = ?"
