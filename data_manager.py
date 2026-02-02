import json
import os


class DataManager:
    FILE_NAME = "expenses.json"

    def load_data(self):
        if not os.path.exists(self.FILE_NAME):
            return []

        with open(self.FILE_NAME, "r") as file:
            return json.load(file)

    def save_data(self, data):
        with open(self.FILE_NAME, "w") as file:
            json.dump(data, file, indent=4)
