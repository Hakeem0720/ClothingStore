import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="clothingstore"
)

cursor = db.cursor()

print("Database Connected Successfully")
