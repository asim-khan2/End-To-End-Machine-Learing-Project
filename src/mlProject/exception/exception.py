import sys
from mlProject import logger

class MlProjectException(Exception):
    def __init__(self, error_message,error_details:sys):
        super().__init__(error_message)
        self.error_message = error_message
        _,_,ex_tb = error_details.exc_info()
        self.lineno = ex_tb.tb_lineno
        self.filename = ex_tb.tb_frame.f_code.co_filename

    def __str__(self):
        return "Error occured in python script name [{0}] line number [{1}] error message [{2}]".format(
            self.filename,self.lineno,str(self.error_message)
        )