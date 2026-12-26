from networksecurity.components.data_ingestion import DataIngestion
from networksecurity.entity.config_entity import DataIngestionConfig
from networksecurity.entity.config_entity import TrainingPipelineConfig


from networksecurity.exception.exception import NetworkSecurityException
from networksecurity.logging.logger import logging
import sys
from datetime import datetime

if __name__=="__main__":
    try:
        logging.info("enter into try block")
        training_pipeline_config=TrainingPipelineConfig()
        data_ingestion_config=DataIngestionConfig(training_pipeline_config)
        data_ingestion=DataIngestion(data_ingestion_config)
        logging.info("Initiate the data ingestion")
        data_ingestion_artifacts=data_ingestion.initiate_data_ingestion()
        print(data_ingestion_artifacts)
  


        
    except Exception as e:
        raise NetworkSecurityException(e,sys)