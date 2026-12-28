from pydantic import BaseModel,EmailStr,Field

from typing import Optional
class Student(BaseModel):
  name:str='nitish'
  age:Optional[int]=None
  email:EmailStr
  cgpa:float=Field(gt=0,it=0,default=5,description='A decimal value represting the cgpa of the student')
  
new_student={'age':32,'email':'abc@gmail.com'}
student=Student(**new_student)
print(student )