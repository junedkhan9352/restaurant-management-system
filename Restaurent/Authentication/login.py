from Restaurent.filehandling.file import handle
from Restaurent.filehandling.path import path


class login:
    def login(self):
        admin = handle().read(path.admin_path)
        email = input("Enter admin email: ").strip().lower()
        password = input("Enter admin password: ").strip()

        if admin["email"].lower() == email and admin["password"] == password:
            print("Admin Login Successful")
            return True

        print("Invalid email or password")
        return False

    def staff_login(self):
        staff_list = handle().read(path.staff_path)
        email = input("Enter staff email: ").strip().lower()
        password = input("Enter staff password: ").strip()

        for staff in staff_list:
            if (
                staff.get("role") == "staff"
                and staff.get("email", "").lower() == email
                and staff.get("password") == password
            ):
                print("Staff Login Successful")
                return True

        print("Invalid email or password")
        return False
