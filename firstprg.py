import os
import pymongo

conn_str = os.getenv("MONGODB_URI", "<set-your-mongodb-uri>")
client = pymongo.MongoClient(conn_str)
	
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
#insert many
myDoc1 = {
		"id_":0,
		"name":"College1",
		"message":"This is pymong demo1"
	}
#myCollection.insert_one([myDoc, myDoc1])
#find one record
results = myCollection.find_one({"name":"Queens"})
#find many records  record
#results = myCollection.find({})
results = myCollection.find({"name":"Queens"})

print(results)
