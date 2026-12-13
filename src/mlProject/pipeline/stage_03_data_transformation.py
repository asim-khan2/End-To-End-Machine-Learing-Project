from mlProject.exception.exception import MlProjectException
from mlProject.config.configuration import ConfigurationManager
from mlProject.components.data_transformation import DataTransformation
from mlProject import logger
import sys

STAGE_NAME = "data transformation"

class DataTransfromationPipeline:
    def __init__(self):
        pass
    def main(self):
        try:
            config = ConfigurationManager()
            data_transformation_config = config.get_data_transformation()
            data_transformation = DataTransformation(data_transformation_config)
            data_transformation.train_test_split()
        except Exception as e:
            raise MlProjectException(e,sys)

if __name__ == "__main__":
    try:
        logger.info(f">>>>> stage {STAGE_NAME} start <<<<<")
        obj = DataTransfromationPipeline()
        obj.main()
        logger.info(f">>>>> stage {STAGE_NAME} completed <<<<<")
    except Exception as e:
        logger.exception(e)
        raise MlProjectException(e, sys)