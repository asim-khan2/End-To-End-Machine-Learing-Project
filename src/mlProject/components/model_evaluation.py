from mlProject.exception.exception import MlProjectException
from mlProject.entity.config_entity import ModelEvaluationConfig
from sklearn.metrics import r2_score,mean_absolute_error,mean_squared_error
import joblib
import sys
from pathlib import Path
import mlflow
import mlflow.sklearn
from urllib.parse import urlparse
import pandas as pd
import numpy as np
from mlProject.utils.common import save_json


class ModelEvaluation:
    def __init__(self,config : ModelEvaluationConfig):
        self.config = config

    def model_evaluation(self,actual,pred):
        try:
            mse = mean_squared_error(actual,pred)
            mae = mean_absolute_error(actual,pred)
            rmse = np.sqrt(mean_squared_error(actual,pred))
            r2 = r2_score(actual,pred)

            return mse,mae,rmse,r2 
        except Exception as e:
            raise MlProjectException(e,sys)

    def log_into_mlflow(self):
        try:
            test_data = pd.read_csv(self.config.test_data_path)
            model = joblib.load(self.config.model_path)

            test_x = test_data.drop([self.config.target_column],axis=1)
            test_y= test_data[[self.config.target_column]]

            ## track the model in the remote server (dagshub)
            # mlflow.set_registry_uri(self.config.mlflow_uri)
            tracking_url_type_store = urlparse(mlflow.get_tracking_uri()).scheme

            with mlflow.start_run():
                predict_qualities = model.predict(test_x)

                (mse,mae,rmse,r2) = self.model_evaluation(test_y,predict_qualities)

                ## save metric score in local

                scores = {
                    "mse":mse,
                    "mae":mae,
                    "rmse":rmse,
                    "r2_score":r2
                }

                save_json(path=Path(self.config.metric_file_name),data=scores)

                mlflow.log_params(self.config.all_params)

                mlflow.log_metric("rmse",rmse)
                mlflow.log_metric("mse",mse)
                mlflow.log_metric("mae",mae)
                mlflow.log_metric("r2",r2)

                  # Model registry does not work with file store
                if tracking_url_type_store != "file":

                    # Register the model
                    # There are other ways to use the Model Registry, which depends on the use case,
                    # please refer to the doc for more information:
                    # https://mlflow.org/docs/latest/model-registry.html#api-workflow
                    mlflow.sklearn.log_model(model, "model", registered_model_name="ElasticNet")
                else:
                    mlflow.sklearn.log_model(model, "model")
        except Exception as e:
            raise MlProjectException(e,sys)