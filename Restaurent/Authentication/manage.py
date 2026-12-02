from Restaurent.Authentication.login import login
from Restaurent.Authentication.singup import Singup_staff
from Restaurent.opration.staff.staff_menu import staff_dasborad
from Restaurent.opration.admin.admin import admin_dasborad
from ..log.log import log_error

class choise:
    def choice(self):
      try:  
        while True:
            print("\n1. Admin login\n2. Staff login\n3. Staff signup\n4. Exit")
            choice = input("Enter your choice: ").strip()

            if choice == "1":
                if login().login():
                   admin_dasborad().menu() 
            elif choice == "2":
                if login().staff_login():
                   staff_dasborad().menu()
            elif choice == "3":
                Singup_staff()
            elif choice == "4":
                print("Exit")
                break
            else:
                print("Invalid choice")
      except Exception as e:
        log_error(e)
        
        