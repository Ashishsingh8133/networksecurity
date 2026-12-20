#This whole code is used to check whether we have successfully connected to pymongo cluster or not
#it will give a ping to cluster and if it is successfully connected to cluster then it will return the 
## message"Connected Successfully "

from pymongo import MongoClient
uri = "mongodb+srv://ashishsinghdsuk_db_user:Ashish008@cluster0.njlashl.mongodb.net/"
client = MongoClient(uri)
try:
    client.admin.command("ping")
    print("Connected successfully")
    client.close()

except Exception as e:
    raise Exception(
        "The following error occurred: ", e)