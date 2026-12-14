from mlProject import logger
import sys
from mlProject.pipeline.stage_01_data_ingestion import DataIngestionPipeline
from mlProject.exception.exception import MlProjectException
from mlProject.pipeline.stage_02_data_validation import DataValidationPipeline
from mlProject.pipeline.stage_03_data_transformation import DataTransfromationPipeline
from mlProject.pipeline.stage_04_model_trainer import ModelTrainerPipeline
from mlProject.pipeline.stage_05_model_evaluation import ModelEvaluationPipeline

STAGE_NAME = "data ingestion"
try:
        logger.info(f">>>>>> stage {STAGE_NAME} started <<<<<<<<X")
        obj = DataIngestionPipeline()
        obj.main()
        logger.info(f">>>>>> stage {STAGE_NAME} completed <<<<<<<<X")
except Exception as e:
    logger.exception(e)
    raise MlProjectException(e,sys)

STAGE_NAME = "data validation"

try:
      
      logger.info(f">>>>>> stage {STAGE_NAME} start <<<<<<<<X")
      obj = DataValidationPipeline()
      obj.main()
      logger.info(f">>>>>> stage {STAGE_NAME} completed <<<<<<<<X")
except Exception as e:
      raise MlProjectException(e,sys)


STAGE_NAME = "data transformation"


try:
    logger.info(f">>>>> stage {STAGE_NAME} start <<<<<")
    obj = DataTransfromationPipeline()
    obj.main()
    logger.info(f">>>>> stage {STAGE_NAME} completed <<<<<")
except Exception as e:
    logger.exception(e)
    raise MlProjectException(e, sys)

STAGE_NAME = "model trainer"

try:
     logger.info(f">>>>> stage {STAGE_NAME} start <<<<<")
     obj = ModelTrainerPipeline()
     obj.main()
     logger.info(f">>>>> stage {STAGE_NAME} completed <<<<<")
except Exception as e:
     raise MlProjectException(e,sys)


STAGE_NAME = "model evaluation"

try:
    logger.info(f">>>>> stage {STAGE_NAME} start <<<<<")
    obj = ModelEvaluationPipeline()
    obj.main()
    logger.info(f">>>>> stage {STAGE_NAME} completed <<<<<")
except Exception as e:
    raise MlProjectException(e,sys)