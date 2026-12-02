
from datetime import datetime
from Restaurent.filehandling.path import *
from Restaurent.filehandling.file import *
from Restaurent.log.log import log_error
from Restaurent.opration.bill.bill import bill


class order:

    def __init__(self):
        self.p = path()
        self.file = handle()
        self.bill = bill()

    # CREATE ORDER
    def add_order(self):

        try:
            data = self.file.read(self.p.order_path)
            menu = self.file.read(self.p.menu_path)

            customer = input("Enter customer name: ")

            items = []
            total = 0

            while True:

                for foods in menu["menu"].values():
                    for food in foods:
                        print(food["id"], food["name"])

                item_id = input("Enter food ID: ")

                found = False

                for foods in menu["menu"].values():
                    for food in foods:

                        if food["id"] == item_id:

                            found = True

                            print("1. Half")
                            print("2. Full")

                            choice = input("Enter choice: ")

                            if choice == "1":
                                price = food["size"]["half"]
                                size = "Half"

                            elif choice == "2":
                                price = food["size"]["full"]
                                size = "Full"

                            else:
                                print("Invalid choice")
                                continue

                            qty = int(input("Enter quantity: "))

                            amount = price * qty
                            total += amount

                            items.append({
                                "name": food["name"],
                                "size": size,
                                "quantity": qty,
                                "price": price,
                                "amount": amount
                            })

                            print("Item added")
                            break

                    if found:
                        break

                if not found:
                    print("Item not found")

                more = input("Add more item? yes/no: ")

                if more.lower() != "yes":
                    break

            if len(items) == 0:
                print("No item selected")
                return

            order_data = {
                "customer": customer,
                "date": datetime.now().strftime("%Y-%m-%d"),
                "items": items,
                "total": total,
                "status": "active"
            }

            data["orders"].append(order_data)

            self.file.get_data(self.p.order_path, data)

            print("Order created successfully")
            print("Total: Rs.", total)
            self.bill.generate_bill(order_data)

        except Exception as e:
            log_error(e)
            print("Order create nahi hua")

    # VIEW ORDER
    def view_order(self):

        data = self.file.read(self.p.order_path)

        for order_data in data["orders"]:

            print("\nCustomer:", order_data["customer"])

            for item in order_data["items"]:
                print(
                    item["name"],
                    item["size"],
                    item["quantity"],
                    item["amount"]
                )

            print("Total:", order_data["total"])
            print("Status:", order_data["status"])

   
    # CANCEL ORDER
    def cancel_order(self):

        data = self.file.read(self.p.order_path)

        customer = input("Enter customer name: ")

        for order_data in data["orders"]:

            if order_data["customer"] == customer:

                order_data["status"] = "cancelled"

                self.file.get_data(self.p.order_path, data)

                self.bill.cancel_bill(customer)

                print("Order cancelled")
                return

        print("Order not found")

    # MAIN MENU
    def order(self):

        while True:

            print("\n1. Create Order")
            print("2. View Order")
            print("3. Cancel Order")
            print("4. View Bills")
            print("5. Exit")

            choice = input("Enter choice: ")

            if choice == "1":
                self.add_order()

            elif choice == "2":
                self.view_order()

            elif choice == "3":
                self.cancel_order()

            elif choice == "4":
                self.bill.view_bills()

            elif choice == "5":
                break

            else:
                print("Invalid choice")
