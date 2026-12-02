
from Restaurent.filehandling.path import path
from Restaurent.filehandling.file import handle
from Restaurent.opration.order.order import order


def view_menu():
    file = handle()
    data = file.read(path().menu_path)

    print("\n========== ROYAL TASTE ==========")
    print("============= MENU =============")

    for category, items in data["menu"].items():

        print("\n", category.upper())
        print("--------------------------------")

        for item in items:
            print("ID:", item["id"])
            print("Name:", item["name"])
            print("Half Price:", item["size"]["half"])
            print("Full Price:", item["size"]["full"])
            print("--------------------------------")


def add_item():
    file = handle()
    menu_path = path().menu_path
    data = file.read(menu_path)

    category = input("Enter category: ").lower()
    item_id = input("Enter item ID: ")
    name = input("Enter item name: ")

    half = int(input("Enter half price: "))
    full = int(input("Enter full price: "))

    if category not in data["menu"]:
        data["menu"][category] = []

    item = {
        "id": item_id,
        "name": name,
        "size": {
            "half": half,
            "full": full
        }
    }

    data["menu"][category].append(item)

    file.get_data(menu_path, data)

    print("Item added successfully")


def delete_item():
    file = handle()
    menu_path = path().menu_path
    data = file.read(menu_path)

    item_id = input("Enter item ID: ")

    for items in data["menu"].values():

        for item in items:

            if item["id"] == item_id:
                items.remove(item)

                file.get_data(menu_path, data)

                print("Item deleted successfully")
                return

    print("Item not found")


def update_item():
    file = handle()
    menu_path = path().menu_path
    data = file.read(menu_path)

    item_id = input("Enter item ID: ")

    for items in data["menu"].values():

        for item in items:

            if item["id"] == item_id:

                item["name"] = input("Enter new name: ")
                item["size"]["half"] = int(input("Enter half price: "))
                item["size"]["full"] = int(input("Enter full price: "))

                file.get_data(menu_path, data)

                print("Item updated successfully")
                return

    print("Item not found")


class menu:

    def menu(self):

        while True:

            print("\n========== ROYAL TASTE ==========")
            print("1. View Menu")
            print("2. Add Item")
            print("3. Delete Item")
            print("4. Update Item")
            print("5. Manage Orders")
            print("6. Exit")
            print("================================")

            choice = input("Enter your choice: ")

            if choice == "1":
                view_menu()

            elif choice == "2":
                add_item()

            elif choice == "3":
                delete_item()

            elif choice == "4":
                update_item()

            elif choice == "5":
                order().order()

            elif choice == "6":
                print("Thank you!")
                break

            else:
                print("Invalid choice")
