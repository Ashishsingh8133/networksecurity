import os
import sys
import pandas as pd
import numpy as np
import pymongo
from sklearn.model_selection import train_test_split

from dotenv import load_dotenv
load_dotenv()

from networksecurity.exception.exception import NetworkSecurityException
from networksecurity.logging.logger import logging

from networksecurity.entity.config_entity import DataIngestionConfig

from networksecurity.entity.artifact_entity import DataIngestionArtifact

MONGO_DB_URL=os.getenv('MONGO_DB_URL')

class DataIngestion:
    def __init__(self,data_ingestion_config:DataIngestionConfig):
        try:
            self.data_ingestion_config=data_ingestion_config
        except Exception as e:
            raise NetworkSecurityException(e,sys)

    def export_collection_as_dataframe(self):
        try:
            self.database_name=self.data_ingestion_config.database_name
            self.collection_name=self.data_ingestion_config.collection_name
            self.mongo_client=pymongo.MongoClient(MONGO_DB_URL)
            collection=self.mongo_client[self.database_name][self.collection_name]
            df=pd.DataFrame(list(collection.find()))

            if '_id' in df.columns.to_list():
                df.drop(columns=['_id'],inplace=True)

            df.replace({'na':np.nan},inplace=True)

            return df
        except Exception as e:
            raise NetworkSecurityException(e,sys)

    def export_data_to_feature_store(self,dataframe:pd.DataFrame):
        try:
            feature_store_file_path=self.data_ingestion_config.feature_store_file_path
            ##create a folder
            dir_path=os.path.dirname(feature_store_file_path)
            os.makedirs(dir_path,exist_ok=True)
            dataframe.to_csv(self.data_ingestion_config.feature_store_file_path,header=True,index=False)
            return dataframe
        except Exception as e:
            raise NetworkSecurityException(e,sys)

    def split_data_to_train_test(self,dataframe:pd.DataFrame):
        try:
            train_set,test_set=train_test_split(dataframe,test_size=self.data_ingestion_config.train_test_split_ratio)

            ##train data
            train_file_path=self.data_ingestion_config.training_file_path
            train_dir_path=os.path.dirname(train_file_path)
            os.makedirs(train_dir_path,exist_ok=True)
            train_set.to_csv(self.data_ingestion_config.training_file_path,header=True,index=False)

            #test data
            test_file_path=self.data_ingestion_config.testing_file_path
            test_dir_path=os.path.dirname(test_file_path)
            os.makedirs(test_dir_path,exist_ok=True)
            test_set.to_csv(self.data_ingestion_config.testing_file_path,header=True,index=False)  
        except Exception as e:
            raise NetworkSecurityException(e,sys)

    def initiate_data_ingestion(self):
        try:
            dataframe=self.export_collection_as_dataframe()
            dataframe=self.export_data_to_feature_store(dataframe)
            self.split_data_to_train_test(dataframe)

            data_ingestion_artifacts=DataIngestionArtifact(trained_file_path=self.data_ingestion_config.training_file_path,
                                                           test_file_path=self.data_ingestion_config.testing_file_path)

            return data_ingestion_artifacts
        except Exception as e:
            raise NetworkSecurityException(e,sys)