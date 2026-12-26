import os
import sys
import pandas as pd
import numpy as np

'''
creating constant variables for Training Pipeline
'''
PIPELINE_NAME:str='networksecurity'
ARTIFACTS_NAME:str='Artifacts'
TARGET_COLUMN='Result'

FILE_NAME:str='phisingData.csv'
TRAIN_FILE_NAME:str='Train.csv'
TEST_FILE_NAME:str='Test.csv'

'''
creating constant variable for Data_Ingestion Pipeline
'''
DATA_INGESTION_COLLECTION_NAME:str='NetworkData'
DATA_INGESTION_DATABASE_NAME:str='AshishAI'
DATA_INGESTION_DIR_NAME:str='data_ingestion'
DATA_INGESTION_FEATURE_STORE_DIR:str='feature_store'
DATA_INGESTION_INGESTED_DIR:str='ingested'
DATA_INGESTION_TRAIN_TEST_SPLIT_RATIO:float=0.2