import logging

logging.basicConfig(format='%(asctime)s - %(levelname)s - %(message)s', filename='employee.log', level=logging.INFO)

class Employee:
    def __init__(self, name, id):
        self.name = name
        self.id = id
        logging.info(f"Created Employee: {self.name} with ID: {self.id}")

    def update_name(self, new_name):
        logging.info(f"Updating name for Employee ID: {self.id} from {self.name} to {new_name}")
        self.name = new_name

    def update_id(self, new_id):
        logging.info(f"Updating ID for Employee {self.name} from {self.id} to {new_id}")
        self.id = new_id

employee_1 = Employee("Alice", 101)
employee_1.update_name("Alice Smith")
employee_1.update_id(102)
