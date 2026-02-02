from expense_service import ExpenseService


class SystemController:
    def __init__(self):
        self._service = ExpenseService()

    def run(self):
        while True:
            print("\n==== Expense Tracker ====")
            print("1. Add Expense")
            print("2. View All Expenses")
            print("3. View Expenses by Category")
            print("4. Exit")

            choice = input("Choose: ")

            if choice == "1":
                title = input("Title: ")
                amount = float(input("Amount: "))
                category = input("Category: ")
                date = input("Date: ")
                self._service.add_expense(title, amount, category, date)

            elif choice == "2":
                self._service.view_expenses()

            elif choice == "3":
                category = input("Enter category: ")
                self._service.view_by_category(category)

            elif choice == "4":
                break

            else:
                print("Invalid choice!")
