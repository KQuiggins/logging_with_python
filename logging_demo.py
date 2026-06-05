import logging

# LOGGING LEVELS - default level is WARNING, which means that only WARNING, ERROR, and CRITICAL messages will be logged. To log INFO and DEBUG messages, you need to set the logging level to INFO or DEBUG.

# DEBUG: Detailed information, typically of interest only when diagnosing problems.

# INFO: Confirmation that things are working as expected.

# WARNING: An indication that something unexpected happened, or indicative of some problem in the near future (e.g., ‘disk space low’). The software is still working as expected.

# ERROR: Due to a more serious problem, the software has not been able to perform some function.

# CRITICAL: A very serious error, indicating that the program itself may be unable to continue running.

logging.basicConfig(format='%(asctime)s - %(levelname)s - %(message)s', filename='test.log', level=logging.INFO)

def add(x, y):
    logging.info(f"Adding {x} and {y}")
    return x + y

def subtract(x, y):
    logging.info(f"Subtracting {y} from {x}")
    return x - y

def multiply(x, y):
    logging.info(f"Multiplying {x} and {y}")
    return x * y

def divide(x, y):
    logging.info(f"Dividing {x} by {y}")
    if y == 0:
        raise ValueError("Denominator cannot be zero.")
    return x / y

num_1 = 10
num_2 = 5

add_result = add(num_1, num_2)
print(f"Addition: {num_1} + {num_2} = {add_result}")

subtract_result = subtract(num_1, num_2)
print(f"Subtraction: {num_1} - {num_2} = {subtract_result}")

multiply_result = multiply(num_1, num_2)
print(f"Multiplication: {num_1} * {num_2} = {multiply_result}")

divide_result = divide(num_1, num_2)
print(f"Division: {num_1} / {num_2} = {divide_result}")