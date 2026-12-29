"""Final project. Saves and loads the expenses."""
import sqlite3

def run(sql, values=()):
    db = sqlite3.connect("expenses.db")
    db.execute("""CREATE TABLE IF NOT EXISTS
        expenses (item TEXT, amount REAL,
                  category TEXT)""")
    rows = db.execute(sql, values).fetchall()
    db.commit()
    db.close()
    return rows

def save(e):
    run("INSERT INTO expenses VALUES (?, ?, ?)",
        (e.item, e.amount, e.category))

def load():
    return run("SELECT * FROM expenses")
