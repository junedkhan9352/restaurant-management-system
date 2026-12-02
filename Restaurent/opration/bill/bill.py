from datetime import datetime
from uuid import uuid4
from Restaurent.filehandling.file import handle
from Restaurent.filehandling.path import path
from Restaurent.log.log import log_error


class bill:
    def __init__(self):
        self.p = path()
        self.file = handle()

    def generate_bill(self, order_data):
        try:
            subtotal = order_data["total"]
            gst = round(subtotal * 5 / 100, 2)
            grand_total = subtotal + gst

            print("\nPayment method:")
            print("1. Cash")
            print("2. UPI")

            while True:
                choice = input("Choose payment method: ").strip()
                if choice == "1":
                    payment_method = "Cash"
                    break
                elif choice == "2":
                    payment_method = "UPI"
                    break
                print("Invalid choice. Enter 1 or 2.")

            bill_data = {
                "bill_no": f"BILL-{datetime.now().strftime('%Y%m%d')}-{uuid4().hex[:6].upper()}",
                "customer": order_data["customer"],
                "date": order_data["date"],
                "items": order_data["items"],
                "subtotal": subtotal,
                "gst": gst,
                "grand_total": grand_total,
                "payment_method": payment_method,
                "status": "paid"
            }

            data = self.file.read(self.p.bill_path)
            data["bills"].append(bill_data)
            self.file.get_data(self.p.bill_path, data)

            print("\n========== ROYAL TASTE ==========")
            print("Bill No:", bill_data["bill_no"])
            print("Customer:", bill_data["customer"])
            print("Date:", bill_data["date"])
            print("Payment:", bill_data["payment_method"])
            print("--------------------------------")
            print(f"{'Item':<18}{'Qty':>5}{'Amount':>10}")

            for item in bill_data["items"]:
                print(f"{item['name']:<18}{item['quantity']:>5}{item['amount']:>10}")

            print("--------------------------------")
            print(f"{'Subtotal':<23}{subtotal:>10}")
            print(f"{'GST (5%)':<23}{gst:>10}")
            print(f"{'Grand Total':<23}{grand_total:>10}")
            print("================================")
        except Exception as e:
            log_error(e)
            print("Bill create nahi hua:", e)

    def view_bills(self):
        try:
            data = self.file.read(self.p.bill_path)

            if len(data["bills"]) == 0:
                print("No bill found")
                return

            for bill_data in data["bills"]:
                print("\nBill No:", bill_data["bill_no"])
                print("Customer:", bill_data["customer"])
                print("Date:", bill_data["date"])
                print("Subtotal:", bill_data["subtotal"])
                print("GST:", bill_data["gst"])
                print("Grand Total:", bill_data["grand_total"])
                print("Payment:", bill_data.get("payment_method", "Not recorded"))
                print("Status:", bill_data["status"])
        except Exception as e:
            log_error(e)
            print("Bills show nahi hue:", e)

    def cancel_bill(self, customer):
        try:
            data = self.file.read(self.p.bill_path)

            for bill_data in reversed(data["bills"]):
                if bill_data["customer"] == customer:
                    bill_data["status"] = "cancelled"
                    self.file.get_data(self.p.bill_path, data)
                    return
        except Exception as e:
            log_error(e)
            print("Bill cancel nahi hua:")
