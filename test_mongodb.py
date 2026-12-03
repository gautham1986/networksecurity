from pymongo import MongoClient
uri = "mongodb+srv://manollagautham_db_user:<dbpwd>@cluster0.zln0kqa.mongodb.net/"
client = MongoClient(uri)
try:
    client.admin.command("ping")
    print("Connected successfully")
    client.close()

except Exception as e:
    raise Exception(
        "The following error occurred: ", e)