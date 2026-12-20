from db_config import get_db_connection

db = get_db_connection()
cur = db.cursor()

cur.execute("""
    SELECT *
    FROM ticket_history
    ORDER BY id DESC
    LIMIT 10
""")

print("LATEST 10 TICKET HISTORY RECORDS:")
for row in cur.fetchall():
    print(row)

cur.close()
db.close()