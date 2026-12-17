import sqlite3

conn = sqlite3.connect("hr_recruitment.db")
cursor = conn.cursor()

cursor.execute("""
    SELECT name
    FROM sqlite_master
    WHERE type='table';
""")

tables = cursor.fetchall()

print("TABLES IN HR DATABASE:")
for table in tables:
    print("-", table[0])

print("\nROW COUNTS:")
for table in tables:
    name = table[0]
    cursor.execute(f"SELECT COUNT(*) FROM {name}")
    print(name, ":", cursor.fetchone()[0], "rows")

conn.close()