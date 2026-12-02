import uuid
import datetime
from ..validation.validation import auth_validation
from Restaurent.log.log import log_error
from ..filehandling.file import*
from..filehandling.path import*




class Singup_staff(auth_validation,handle):
  
    def __init__(self):
         try:    
            ob=handle()
            self.dict={}
            list=ob.read(path.staff_path)
            list=ob.read(path.staff_path)
            self.dict["id"]=uuid.uuid4().hex[:4]
            self.valid_name(self.dict)
            self.dict["role"]="staff"
            list.append(self.dict)
            now = datetime.datetime.now()
            date = now.strftime("%d-%m-%y")
            print(date)
            ob.get_data(path.staff_path, list)
            print("-------STAAFF SIGNUP SUCCESFULL--------")
         except Exception as e:
           log_error(e)
           print("singup nhi ho sakta ")
   

