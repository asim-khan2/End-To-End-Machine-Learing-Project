from mlProject.constants import *
import sys
from mlProject.exception.exception import MlProjectException
from mlProject.entity.config_entity import (DataIngestionConfig,
                                            DataValidationConfig,
                                            DataTransformationConfig,
                                            ModelTrainerConfig,
                                            ModelEvaluationConfig)
from mlProject.utils.common import read_yaml,create_directories

class ConfigurationManager:
    def __init__(
            self,
            config_file_path = CONFIG_FILE_PATH,
            params_file_path = PARAMS_FILE_PATH,
            schema_file_path = SCHEMA_FILE_PATH):
        
        self.config = read_yaml(config_file_path)
        self.params = read_yaml(params_file_path)
        self.schema = read_yaml(schema_file_path)

        create_directories([self.config.artifacts_root])

    def get_data_ingestion_config(self)->DataIngestionConfig:
        try:
            config = self.config.data_ingestion

            create_directories([config.root_dir])

            data_ingestion_config = DataIngestionConfig(
                root_dir=config.root_dir,
                source_url=config.source_url,
                local_data_file=config.local_data_file,
                unzip_dir=config.unzip_dir
            )

            return data_ingestion_config
        except Exception as e:
            raise MlProjectException(e,sys)

    def get_data_validation_config(self,) -> DataValidationConfig:
        try:
            config = self.config.data_validation
            schema = self.schema.COLUMNS

            create_directories([config.root_dir])

            data_validation_config = DataValidationConfig(
                root_dir=config.root_dir,
                unzip_data_dir=config.unzip_data_dir,
                STATUS_FILE=config.STATUS_FILE,
                all_schema=schema
            )
            return data_validation_config
        except Exception as e:
            raise MlProjectException(e,sys)

    def get_data_transformation(self)->DataTransformationConfig:
            try:
                config = self.config.data_transformation
        
                create_directories([config.root_dir])
        
                data_transformation_config = DataTransformationConfig(
                    root_dir=Path(config.root_dir),
                    data_path=Path(config.data_path)
                )
                return data_transformation_config
            except Exception as e:
                raise MlProjectException(e,sys)

    def get_model_trainer_config(self) -> ModelTrainerConfig:
            try:
                config = self.config.model_trainer
                params = self.params.ElasticNet
                schema = self.schema.TARGET_COLUMN
    
                create_directories([config.root_dir])
    
                model_trainer_config = ModelTrainerConfig(
                    root_dir=Path(config.root_dir),
                    trian_data_path=Path(config.train_data_path),
                    test_data_path=Path(config.test_data_path),
                    model_name=str(config.model_name),
                    alpha=float(params.alpha),
                    l1_ratio=float(params.l1_ratio),
                    target_column=str(schema.name)
                )
    
                return model_trainer_config
            except Exception as e:
                raise MlProjectException(e,sys)

    def get_model_evaluation_config(self)->ModelEvaluationConfig:
            try:
                config = self.config.model_evaluation
                params = self.params
                schema = self.schema.TARGET_COLUMN
    
                create_directories([config.root_dir])
    
                model_evaluation_config = ModelEvaluationConfig(
                    root_dir=Path(config.root_dir),
                    test_data_path=Path(config.test_data_path),
                    model_path=Path(config.model_path),
                    metric_file_name=Path(config.metric_file_name),
                    all_params=dict(params.ElasticNet),
                    target_column=str(schema.name),
                    #mlflow_uri= "<ulr of dagshub>" ##if you have the dagshub url you can past here
                )
    
                return model_evaluation_config
            except Exception as e:
                raise MlProjectException(e,sys)
        
    