from ..order.order import order
from ...booking.booking import booking
class staff_dasborad:

     def menu(self):
          while True:

            print("\n===== SATFF DASBORAD =====")
            print("1.ORDER place")
            print("2.TABLE BOOKING")
            print("3.Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                order().order()

            elif choice == "2":
                booking().table_booking_menu()

            elif choice == "3":
                print("Thank you!")
                break

            else:
                print("Invalid choice!")


