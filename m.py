from networksecurity.exception.exception import NetworkSecurityException
from networksecurity.logging.logger import logging
import sys

from networksecurity.entity.artifact_entity import DataIngestionArtifact
from networksecurity.entity.config_entity import DataIngestionConfig
from networksecurity.entity.config_entity import TrainingPipelineConfig

from networksecurity.components.data_ingestion import DataIngestion

if __name__=="__main__":
    try:
        training_pipeline_config=TrainingPipelineConfig()
        data_ingestion_config=DataIngestionConfig(training_pipeline_config)
        data_ingestion=DataIngestion(data_ingestion_config)
        data_ingestion_artifacts=data_ingestion.initiate_data_ingestion()
        print(data_ingestion_artifacts)
    except Exception as e:
        raise NetworkSecurityException(e,sys)
