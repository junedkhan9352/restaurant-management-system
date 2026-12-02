from ..order.order import order
from ...booking.booking import *
from ...report.report import report
from ...opration.bill.bill import bill
from..menu.menu import *
class admin_dasborad:

     def menu(self):
          while True:

            print("\n===== ADDMIN DASBORAD =====")
            print("1.order mangement")
            print("2.menu mangment")
            print("3.report")
            print("4.view bills")
            print("5.exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                order().order()
                
            elif choice == "2":
                menu().menu()

            elif choice=="3":
               report().generate_report()

            elif choice=="4":
               bill().view_bills()

            elif choice=="5":
                print("Thank you!")
                break

            else:
                print("Invalid choice!")


