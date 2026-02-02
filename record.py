class Record:
    def __init__(self, record_id):
        self._record_id = record_id

    def get_id(self):
        return self._record_id

    def to_dict(self):
        raise NotImplementedError("Subclasses must implement this method")
