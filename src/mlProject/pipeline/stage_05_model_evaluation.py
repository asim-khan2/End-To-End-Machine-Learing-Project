from mlProject.exception.exception import MlProjectException
from mlProject.config.configuration import ConfigurationManager
from mlProject.components.model_evaluation import ModelEvaluation
from mlProject import logger
import sys


STAGE_NAME = "model evaluation"

class ModelEvaluationPipeline():
    def __init__(self):
        pass

    def main(self):
        try:
            config = ConfigurationManager()
            model_evaluation_config = config.get_model_evaluation_config()
            model_evaluation = ModelEvaluation(model_evaluation_config)
            model_evaluation.log_into_mlflow()
        except Exception as e:
            raise MlProjectException(e,sys)


if __name__ == "__main__":
    try:
        logger.info(f">>>>> stage {STAGE_NAME} start <<<<<")
        obj = ModelEvaluationPipeline()
        obj.main()
        logger.info(f">>>>> stage {STAGE_NAME} completed <<<<<")
    except Exception as e:
        raise MlProjectException(e,sys)