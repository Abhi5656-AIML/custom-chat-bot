import logging
import os
from datetime import datetime


class CustomLogger:
    """this class handles logging data with time stamps  """

    def __init__(self):
        self.log_dir='logs'
        os.makedirs(self.log_dir,exist_ok=True)
        current_time_stamp=f"{datetime.now().strftime('%Y-%m-%d-%H-%M-%S')}"
        self.log_filename=f"log_{current_time_stamp}.log"
        self.log_path=os.path.join(self.log_dir,self.log_filename)
        logging.basicConfig(filename=self.log_path,filemode='a',format='[%(asctime)s] -  %(name)s - %(levelname)s - %(message)s')
        self.logger=logging.getLogger()

    def get_logger(self):
        return self.logger