import mysql.connector

# Connect Python to MySQL
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Manju@12345",
    database="tasknova"
)

# Cursor helps execute SQL queries
cursor = db.cursor()

print("✅ Database Connected Successfully")