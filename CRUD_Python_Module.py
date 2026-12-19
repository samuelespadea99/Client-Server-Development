# Example Python Code to Insert a Document 

from pymongo import MongoClient 
from bson.objectid import ObjectId 
import getpass
class AnimalShelter(object): 
    """ CRUD operations for Animal collection in MongoDB """ 

    def __init__(self, username, password): 
        # Initializing the MongoClient. This helps to access the MongoDB 
        # databases and collections. This is hard-wired to use the aac 
        # database, the animals collection, and the aac user. 
        # 
        # You must edit the password below for your environment. 
        # 
        # Connection Variables 
        # 
        USER = username
        PASS = password
        HOST = 'localhost' 
        PORT = 27017 
        DB = 'aac' 
        COL = 'animals' 
        # 
        # Initialize Connection 
        # 
        self.client= MongoClient(host=HOST, port=PORT, username=USER, password=PASS, authSource='admin')
        self.database = self.client['%s' % (DB)] 
        self.collection = self.database['%s' % (COL)] 

    # Create a method to return the next available record number for use in the create method
            
    # Complete this create method to implement the C in CRUD. 
    def create(self, data):
        try:
            if data:
                result = self.collection.insert_one(data)
                return result.acknowledged
            return False
        except Exception as e:
            print("Error creating document:", e)
            return False

    # Create method to implement the R in CRUD.
    def read(self,query):
        try:
            return list(self.collection.find(query))
        except Exception as e:
            print("Error for reading the document:",e)
            return[]
      # method U in CRUD
    def update(self,query,new_data):
        try:
            result= self.collection.update_many(query,{"$set":new_data})
            return result.modified_count
        except Exception as e:
            print("Error updating the documents:",e)
            return 0
        
        # method D in CRUD
    def delete(self,query):
        try:
            result= self.collection.delete_many(query)
            return result.deleted_count
        except Exception as e:
            print( "Error in deliting:",e)
            return 0