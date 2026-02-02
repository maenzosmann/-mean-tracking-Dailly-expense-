from record import Record


class Expense(Record):
    def __init__(self, record_id, title, amount, category, date):
        super().__init__(record_id)
        self._title = title
        self._amount = amount
        self._category = category
        self._date = date

    def get_details(self):
        return f"{self._title} | {self._amount}$ | {self._category} | {self._date}"

    def to_dict(self):
        return {
            "id": self.get_id(),
            "title": self._title,
            "amount": self._amount,
            "category": self._category,
            "date": self._date
        }
