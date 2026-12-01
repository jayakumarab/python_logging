import logging

logging.basicConfig(level=logging.INFO)

try:
    a = 10
    b = 0

    result = a / b #division

except ZeroDivisionError:
    logging.error("Cannot divide by zero")