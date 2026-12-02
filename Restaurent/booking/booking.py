
import uuid
from Restaurent.filehandling.path import *
from Restaurent.filehandling.file import *


class booking:

    def __init__(self):
        self.p = path()
        self.file = handle()
        self.total_tables = 10

    # BOOK TABLE
    def book_table(self):

        self.data = self.file.read(self.p.booking_path)

        name = input("Enter customer name: ")
        mobile = input("Enter mobile number: ")
        date = input("Enter booking date(dd/m/yyyy): ")
        time = input("Enter booking time(HH:MM: ")
        table = input("Enter table number: ")

        for item in self.data["bookings"]:

            if (item["table"] == table and
                item["date"] == date and
                item["time"] == time and
                item["status"] == "confirmed"):

                print("Table already booked!")
                return

        data = {
            "booking_id": uuid.uuid4().hex[:4],
            "name": name,
            "mobile": mobile,
            "date": date,
            "time": time,
            "table": table,
            "status": "confirmed"
        }

        self.data["bookings"].append(data)

        self.file.get_data(self.p.booking_path, self.data)

        print("Booking successful!")

    # VIEW BOOKING
    def view_booking(self):

        self.data = self.file.read(self.p.booking_path)

        for item in self.data["bookings"]:

            print("------------------------")
            print("Booking ID:", item["booking_id"])
            print("Name:", item["name"])
            print("Mobile:", item["mobile"])
            print("Date:", item["date"])
            print("Time:", item["time"])
            print("Table:", item["table"])
            print("Status:", item["status"])

    # TABLE STATUS
    def table_status(self):

        self.data = self.file.read(self.p.booking_path)

        date = input("Enter booking date: ")
        time = input("Enter booking time: ")

        booked = set()

        for item in self.data["bookings"]:

            if (item["date"] == date and
                item["time"] == time and
                item["status"] == "confirmed"):

                booked.add(item["table"])

        booked_tables = len(booked)
        available_tables = self.total_tables - booked_tables

        print("------------------------")
        print("Total Tables:", self.total_tables)
        print("Booked Tables:", booked_tables)
        print("Available Tables:", available_tables)

    # CANCEL BOOKING
    def cancel_booking(self):

        self.data = self.file.read(self.p.booking_path)

        booking_id = input("Enter Booking ID: ")

        for item in self.data["bookings"]:

            if item["booking_id"] == booking_id:

                if item["status"] == "confirmed":

                    item["status"] = "cancelled"

                    self.file.get_data(self.p.booking_path, self.data)

                    print("Booking cancelled!")
                    return

                else:
                    print("Booking already cancelled!")
                    return

        print("Booking ID not found!")


    def table_booking_menu(self):
        while True:

            print("\n===== ROYAL TASTE =====")
            print("1. Book Table")
            print("2. View Booking")
            print("3. Table Status")
            print("4. Cancel Booking")
            print("5. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                self.book_table()

            elif choice == "2":
                self.view_booking()

            elif choice == "3":
                self.table_status()

            elif choice == "4":
                self.cancel_booking()

            elif choice == "5":
                print("Thank you!")
                break

            else:
                print("Invalid choice!")
# ob.book_table
# ob.cancel_booking
# ob.table_status
# ob.view_booking
