from database import get_db
def create_table():
    establish=get_db()
    cursor=establish.cursor()

    cursor.execute(
        """
CREATE TABLE IF NOT EXISTS Users(
ID INTEGER PRIMARY KEY AUTOINCREMENT,
Username TEXT UNIQUE NOT NULL,
Email TEXT UNIQUE NOT NULL,
Hash_password TEXT NOT NULL

)
"""
    )
    establish.commit()
    establish.close()
