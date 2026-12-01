import logging

logging.basicConfig(level=logging.DEBUG)

logging.debug("This is debug message")
logging.info("Application started")
logging.warning("Low storage")
logging.error("somthing went wrong")
logging.critical("application crashed")