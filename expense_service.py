from expense import Expense
from data_manager import DataManager


class ExpenseService:
    def __init__(self):
        self._data_manager = DataManager()
        self._expenses = self._data_manager.load_data()

    def _generate_id(self):
        return len(self._expenses) + 1

    def add_expense(self, title, amount, category, date):
        expense = Expense(self._generate_id(), title, amount, category, date)
        self._expenses.append(expense.to_dict())
        self._data_manager.save_data(self._expenses)

    def view_expenses(self):
        for exp in self._expenses:
            print(f"{exp['id']} - {exp['title']} | {exp['amount']}$ | {exp['category']} | {exp['date']}")

    def view_by_category(self, category):
        for exp in self._expenses:
            if exp['category'].lower() == category.lower():
                print(f"{exp['title']} | {exp['amount']}$ | {exp['date']}")
