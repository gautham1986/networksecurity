'''
- Defines a custom error class, NetworkSecurityException, for the project.
- When you create it, it takes the error message and the sys module.
- It uses sys.exc_info() to find the file name and line number where the error happened.
- __str__ turns this into a readable message: "Error occured in python script name [file] line number [line] error message [message]".
- The block at the bottom is a test. It logs "Enter the try block", then runs 1/0 to force an error and raises the custom exception.
- The test imports networksecurity.logging.logger, so it needs the project to be run as a package.'''


import sys
from networksecurity.logging import logger

class NetworkSecurityException(Exception):
    def __init__(self,error_message,error_details:sys):
        self.error_message = error_message
        _,_,exc_tb = error_details.exc_info()
        
        self.lineno=exc_tb.tb_lineno
        self.file_name=exc_tb.tb_frame.f_code.co_filename 
    
    def __str__(self):
        return "Error occured in python script name [{0}] line number [{1}] error message [{2}]".format(
        self.file_name, self.lineno, str(self.error_message))
        
if __name__=='__main__':
    try:
        logger.logging.info("Enter the try block")
        a=1/0
        print("This will not be printed",a)
    except Exception as e:
           raise NetworkSecurityException(e,sys)