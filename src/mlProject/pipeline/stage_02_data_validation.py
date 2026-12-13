from mlProject.config.configuration import ConfigurationManager
from mlProject.components.data_validation import DataValidation
from mlProject.exception.exception import MlProjectException
from mlProject import logger
import sys

STAGE_NAME = "data validation"

class DataValidationPipeline:
    def __init__(self):
        pass
    def main(self):
        try:
            logger.info(f">>>>> stage {STAGE_NAME} start <<<<<x")

            config = ConfigurationManager()
            data_validation_config = config.get_data_validation_config()
            data_validation = DataValidation(data_validation_config)
            data_validation.validation_all_columns()

            logger.info(f">>>>> stage {STAGE_NAME} completed <<<<<x")

        except Exception as e:
            raise MlProjectException(e,sys)

if __name__ == "__main__":
    try:
        logger.info(f">>>>> stage {STAGE_NAME} start <<<<<")
        obj = DataValidationPipeline()
        obj.main()
        logger.info(f">>>>> stage {STAGE_NAME} completed <<<<<")
    except Exception as e:
        logger.exception(e)
        raise MlProjectException(e, sys)