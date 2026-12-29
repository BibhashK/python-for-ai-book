"""Topic 56. Run it with:  python apps/database.py"""
import sqlite3

db = sqlite3.connect("costs.db")
db.execute("""CREATE TABLE IF NOT EXISTS costs
    (id INTEGER PRIMARY KEY, item TEXT,
     amount REAL)""")

db.executemany(
    "INSERT INTO costs (item, amount) VALUES (?, ?)",
    [("tea", 2.5), ("train", 30.0), ("tea", 3.0)])
db.commit()

sql = "SELECT SUM(amount) FROM costs WHERE item = ?"
print(db.execute(sql, ("tea",)).fetchone()[0])
