import os
from mlProject import logger
from sklearn.model_selection import train_test_split
import pandas as pd
import sys
from mlProject.exception.exception import MlProjectException
from mlProject.entity.config_entity import DataTransformationConfig

class DataTransformation:
    def __init__(self,config:DataTransformationConfig):
        self.config = config

        ## Note: we can perform different different tast like encoding scaler etc.

    def train_test_split(self):
        try:
            data = pd.read_csv(self.config.data_path)

            train,test = train_test_split(data)

            train.to_csv(os.path.join(self.config.root_dir,"train.csv"),index=False)
            test.to_csv(os.path.join(self.config.root_dir,"test.csv"),index=False)

            logger.info("split data into train and test")
            logger.info(train.shape)
            logger.info(test.shape)
        except Exception as e:
            raise MlProjectException(e,sys)