import logging

logging.basicConfig(
    filename="app.log",
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logging.debug("Check Error")
logging.info("Application started")
logging.warning("Please check the input")
logging.error("Database connection failed")