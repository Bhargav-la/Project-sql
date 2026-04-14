import sqlite3
database = 'basketball.sqlite'

conn = sqlite3.connect(database)
print("Opened successfully")
cursor = conn.cursor()
import pandas as pd

teams = pd.read_sql("""SELECT * FROM TEAM""",conn)
print(teams)

cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
tables = cursor.fetchall()
print("Tables")
for table in tables:
    print(table[0])

best_players = pd.read_sql("""SELECT Team.full_name, count(DISTINCT Draft.Id_player) from Draft join Team Group by Team.full_name ORDER BY Draft.Id_player DESC limit 10""",conn)