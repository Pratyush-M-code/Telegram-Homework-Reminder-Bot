import sqlite3

con = sqlite3.connect('homework.db')
row = con.execute("SELECT sql FROM sqlite_master WHERE name='homework_items'").fetchone()
print(row[0])
