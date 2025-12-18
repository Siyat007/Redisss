import sqlite3

def get_db():
    establish=sqlite3.connect("Auth_DB")
    establish.row_factory=sqlite3.Row
    return establish 
