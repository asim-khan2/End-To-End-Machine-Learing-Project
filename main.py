from mlProject import logger
import sys
from mlProject.pipeline.stage_01_data_ingestion import DataIngestionPipeline
from mlProject.exception.exception import MlProjectException

STAGE_NAME = "data ingestion"
try:
        logger.info(f">>>>>> stage {STAGE_NAME} started <<<<<<<<X")
        obj = DataIngestionPipeline()
        obj.main()
        logger.info(f">>>>>> stage {STAGE_NAME} completed <<<<<<<<X")
except Exception as e:
    logger.exception(e)
    raise MlProjectException(e,sys)