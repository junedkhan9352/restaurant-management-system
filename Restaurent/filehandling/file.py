import json
class handle:
    def read(self, path):
        with open(path, "r") as f:
            return json.load(f)

    def get_data(self, path, data):
        with open(path, "w") as f:
            json.dump(data, f, indent=4)