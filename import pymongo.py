import os
import pymongo

conn_str = os.getenv("MONGODB_URI", "<set-your-mongodb-uri>")
#try:
	client = pymongo.MongoClient(conn_str)
#except Exception:
#	print("Error:" + Exception)
	
#Step 3: Create a db
myDb = client["test"]

#print (client.list_database_names())
     
#Step 4: Create a collection
myCollection = myDb["Firstdb"]
#Step 5: Create a document/ record

myDoc = {
		"id_":0,
		"name":"Queens",
		"message":"This is pymong demo"
	}

#insert the document
myCollection.insert_one(myDoc)
