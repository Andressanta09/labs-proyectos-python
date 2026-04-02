import os
import mysql.connector

db = mysql.connector.connect(
    host = "localhost",
    user = "root",
    passwd = os.getenv("MYSQL_PASSWORD", "<set-your-mysql-password>"),
    database = "testdatabase"
)

if db.is_connected():
    db_info = db.get_server_info()
    print("Conectado a MySQL Server versión ", db_info)

cursor = db.cursor()
cursor.execute("SHOW TABLES")
tables = cursor.fetchall()
print("Tablas en la base de datos:")
for table in tables:
    print(table[0])

mycursor = db.cursor()

mycursor.execute("DESCRIBE test1")

for x in mycursor:
    print(x)

#mycursor.execute("SELECT * FROM Person")

#for x in mycursor:
#    print(x)

#query = "INSERT INTO Person (name, age) VALUES (%s, %s)"
#values = [
#    ("Tim", 19)
#]
