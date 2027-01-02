import os
import sys
from datetime import datetime
import pymongo
import pandas as pd

from dotenv import load_dotenv
load_dotenv()

import json

MONGO_DB_URL=os.getenv('MONGO_DB_URL')

import certifi
ca=certifi.where()

from networksecurity.exception.a import NetworkSecurityException
from networksecurity.logging.a import logging

class ExtractNetworkData:
    def __init__(self):
        try:
            pass
        except Exception as e:
            raise NetworkSecurityException(e,sys)

    def csv_to_json_converter(self,file_path:str):
        try:
            data=pd.read_csv(file_path)
            data.reset_index(drop=True,inplace=True)
            records=list(json.loads(data.T.to_json).values())     
            return records       
        except Exception as e:
            raise NetworkSecurityException(e,sys)

    def insert_data_mongoDb(self,records,database,collection):
        try:
            self.records=records
            self.database=database
            self.collection=collection

            self.mongo_client=pymongo.MongoClient(MONGO_DB_URL)

            self.database=self.mongo_client[self.database]
            self.collection=self.database[self.collection]
            self.collection.insert_many(records)
            return (len(self.records))
        except Exception as e:
            raise NetworkSecurityException(e,sys)


if __name__=="__main__":
    try:
        DATABASE='ASHISHAI'
        COLLECTION="NetworkData"
        FILE_PATH='Network_Data/phisingData.csv'

        networkobj=ExtractNetworkData()
        records=networkobj.csv_to_json_converter(file_path=FILE_PATH)
        print(records)

        no_of_records=networkobj.insert_data_mongoDb(records=records,database=DATABASE,collection=COLLECTION)
        print(no_of_records)
    except Exception as e:
        raise NetworkSecurityException(e,sys)