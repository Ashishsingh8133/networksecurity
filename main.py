from networksecurity.components.data_ingestion import DataIngestion
from networksecurity.components.data_validation import DataValidation
from networksecurity.entity.config_entity import DataIngestionConfig,DataValidationConfig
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
        logging.info("Data Ingestion has been completed")
        
        logging.info("Initiate the data validation ")
        data_validation_config=DataValidationConfig(training_pipeline_config)
        data_validation=DataValidation(data_validation_config=data_validation_config,data_ingestion_artifact=data_ingestion_artifacts)
        data_validation_artifact=data_validation.initiate_data_validation()
        print(data_validation_artifact)
        logging.info("Data Validation has been completed")

  


        
    except Exception as e:
        raise NetworkSecurityException(e,sys)