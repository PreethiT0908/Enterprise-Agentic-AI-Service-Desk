from db_config import get_db_connection

db = get_db_connection()
cur = db.cursor()

cur.execute("""
    SELECT table_name
    FROM information_schema.tables
    WHERE table_schema = 'public'
    ORDER BY table_name
""")

tables = cur.fetchall()

print("DATABASE TABLES:")
for table in tables:
    print(table[0])

cur.close()
db.close()