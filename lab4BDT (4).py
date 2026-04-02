import os
import mysql.connector
from datetime import datetime  

db = mysql.connector.connect(
        host="localhost",
        user="root",
        passwd=os.getenv("MYSQL_PASSWORD", "<set-your-mysql-password>"),
        database="testdatabase"
    )

# verde desde aca     
mycursor = db.cursor()

mycursor.execute('CREATE TABLE Person (name VARCHAR(50), age smallint UNSIGNED, personID int PRIMARY KEY AUTO_INCREMENT)')

mycursor.execute("INSERT INTO Person (name, age) VALUES (%s,%s)", ("Joe", 22))
db.commit()

mycursor.execute("SELECT * FROM Person")

for x in mycursor:
    print(x)

    
mycursor = db.cursor()

mycursor.execute("CREATE TABLE Test (name VARCHAR(50) NOT NULL, created datetime NOT NULL, gender ENUM('M', 'F', 'O') NOT NULL, id int PRIMARY KEY NOT NULL AUTO_INCREMENT)")
mycursor.execute("INSERT INTO Test (name, created, gender) VALUES (%s,%s,%s)", ("Joey", datetime.now(), "F"))

mycursor.execute("SELECT id, name FROM Test WHERE gender = 'F' ORDER BY id DESC")

mycursor.execute("ALTER TABLE Test ADD COLUMN food VARCHAR(50) NOT NULL")

mycursor.execute("ALTER TABLE Test DROP food")

mycursor.execute("ALTER TABLE Test CHANGE first_name first_name VARCHAR(4)")

mycursor.execute("DESCRIBE Test")
print(mycursor.fetchone())

for x in mycursor:
    print(x)


#VIDEO 3

user = [("Tim", "techwithin", "12345", "tim@mail.com"),
        ("joe", "joey123", "password123", "joe@hotmail.com"),
        ("sarah", "sarah123", "pass234", "sarah123@gmail")]

#verde 1 hasta aca

users = [("Tim", "techwithin"),
        ("joe", "joey123"),
        ("sarah", "sarah123")]

user_scores = [(45,100),               
               (30,200),
               (46,124)]

mycursor = db.cursor()

Q1 = "CREATE TABLE Users (id int PRIMARY KEY AUTO_INCREMENT, name VARCHAR(50), passwd VARCHAR(50)) "

Q2 = "CREATE TABLE Scores (userId int PRIMARY KEY, FOREIGN KEY(userId) REFERENCES Users(id), game1 int DEFAULT 0, game2 int DEFAULT 0)"  

#verde dos inicia 
mycursor.execute(Q1)
mycursor.execute(Q2)

mycursor.execute("SHOW TABLES")
#verde 2 finaliza

Q3 = "INSERT INTO Users (name, passwd) VALUES (%s, %s)"
Q4 = "INSERT INTO Scores (userid, game1, game2) VALUES(%s,%s, %s)"


for x, user in enumerate(users): 
    print(user)
    mycursor.execute(Q3, user)
    last_id = mycursor.lastrowid
    mycursor.execute(Q4, (last_id,) + user_scores[x])

db.commit()

mycursor.execute("SELECT * FROM Scores")
for x in mycursor:
    print(x)

mycursor.execute("SELECT * FROM Users")
for x in mycursor:
    print(x)