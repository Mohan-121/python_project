import sqlite3

conn = sqlite3.connect('crop_history.db')   # change name if your db is different
c = conn.cursor()

# Show table structure
c.execute("PRAGMA table_info(predictions)")
columns = c.fetchall()

print("Columns in 'predictions' table:")
for col in columns:
    print(col)

conn.close()