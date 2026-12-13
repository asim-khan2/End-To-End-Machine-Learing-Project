from mlProject.config.configuration import ConfigurationManager
from mlProject.components.model_trainer import ModelTrainer
from mlProject.exception.exception import MlProjectException
from mlProject import logger
import sys


STAGE_NAME = "data transformation"

class ModelTrainerPipeline:
    def __init__(self):
        pass

    def main(self):
        try:
            config = ConfigurationManager()
            model_trainer_config = config.get_model_trainer_config()
            model_trainer = ModelTrainer(model_trainer_config)
            model_trainer.train()
        except Exception as e:
            raise MlProjectException(e,sys)

if __name__ == "__main__":
    try:
        logger.info(f">>>>> stage {STAGE_NAME} start <<<<<")
        obj = ModelTrainerPipeline()
        obj.main()
        logger.info(f">>>>> stage {STAGE_NAME} completed <<<<<")
    except Exception as e:
        raise MlProjectException(e,sys)