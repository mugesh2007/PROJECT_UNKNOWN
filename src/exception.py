import sys 
from src.logger import logging

def error_massage_details(error, error_detail: sys):
    _,_,exe_tb =error_detail.exc_info()
    filename = exe_tb.tb_frame.f_code.co_filename
    error_massage = "Error occured in pythom script name [{0}] line number [{1}] error massage [{2}]".format(filename, exe_tb.tb_lineno, str(error))


class CustomException(Exception):
    def __init__(self, error_massage, error_detail: sys):
        super().__init__(error_massage)
        self.error_massage = error_massage_details(error_massage, errom_detail=error_detail)

    def __str__(self):
        return self.error_massage

if __name__ == "__main__":
    try:
        a=1/0
    except Exception as e:
        logging.info("Divide by zero error")
        raise CustomException(e,sys)