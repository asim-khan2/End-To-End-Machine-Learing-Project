from mlProject.config.configuration import ConfigurationManager
from mlProject.components.data_ingestion import DataIngestion
from mlProject import logger
from mlProject.exception.exception import MlProjectException
import sys

STAGE_NAME = "data ingestion"

class DataIngestionPipeline:
    def __init__(self):
        pass

    def main(self):
        config = ConfigurationManager()
        data_ingeston_config = config.get_data_ingestion_config()
        data_ingestion = DataIngestion(data_ingeston_config)
        data_ingestion.download_file()
        data_ingestion.extract_zip_file()

if __name__ == "__main__":
    try:
        logger.info(f">>>>>> stage {STAGE_NAME} started <<<<<<<<X")
        obj = DataIngestionPipeline()
        obj.main()
        logger.info(f">>>>>> stage {STAGE_NAME} completed <<<<<<<<X")
    except Exception as e:
        logger.exception(e)
        raise MlProjectException(e,sys)