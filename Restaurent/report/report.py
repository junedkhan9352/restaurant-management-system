
from datetime import date, timedelta

from Restaurent.filehandling.file import handle
from Restaurent.filehandling.path import path


class report:
    def __init__(self):
        self.p = path()
        self.file = handle()

    def generate_report(self):
        print("\n1. Daily Report")
        print("2. Weekly Report")
        print("3. Monthly Report")
        print("4. Yearly Report")
        choice = input("Choose report (1/2/3/4): ")

        today = date.today()
        if choice == "1":
            start_date = today
            title = "DAILY REPORT"
        elif choice == "2":
            start_date = today - timedelta(days=6)
            title = "WEEKLY REPORT"
        elif choice == "3":
            start_date = date(today.year, today.month, 1)
            title = "MONTHLY REPORT"
        elif choice == "4":
            start_date = date(today.year, 1, 1)
            title = "YEARLY REPORT"
        else:
            print("Invalid choice.")
            return

        order_data = self.file.read(self.p.order_path)
        total = 0
        found = False

        print("             \n-----", title, "-----   ")
        print(f"{'Item':<20} | {'Price':>8} | {'Qty':>5} | {'Amount':>10}")

        for order in order_data["orders"]:
            if order.get("status") != "active":
                continue

            try:
                order_date = date.fromisoformat(order["date"])
            except (KeyError, ValueError, TypeError):
                continue

            if order_date < start_date or order_date > today:
                continue

            for item in order["items"]:
                amount = item["price"] * item["quantity"]
                total += amount
                found = True
                print(
                    f"{item['name']:<20} | {item['price']:>8} | "
                    f"{item['quantity']:>5} | {amount:>10}"
                )

        if not found:
            print("No sales found for this period.")
            return

        gst = total * 5 / 100
        print("-" * 52)
        print(f"{'Total':<20} | {'':>8} | {'':>5} | {total:>10}")
        print(f"{'GST (5%)':<20} | {'':>8} | {'':>5} | {gst:>10}")
        print(f"{'Grand Total':<20} | {'':>8} | {'':>5} | {total + gst:>10}")


if __name__ == "__main__":
    report().generate_report()