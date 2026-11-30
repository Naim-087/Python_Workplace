#       Pydantic is a Python library that uses type annotations to perform runtime data validation, parsing, and serialization.
#In simple words:
#       Pydantic ensures that the data entering your application follows the structure and rules you define.

from pydantic import BaseModel
from typing import List,Dict

class Student(BaseModel):       #1.Parent class for defining data models
    name:str
    age:int
    weight:float
    books: List[str]
    address:Dict[str,str]

#you can call it a dictionary / json formar

stduent_info={                   # 2.Attributes describing your data
    'name':'Mahim',
    'age':13,
    'weight':35.07,
    'books':['Crucheder der Itihash','Fiqhul Akbar'],
    'address':{
        'email':'mahim@gmail.com',
        'phone':'043453443'
    }
    
}

# Unpack your dictionary
stduent1 =Student(**stduent_info)

#print stduent with object
def insert_patient_data(stduent :Student):
    print(stduent.name)
    print(stduent.age)
    print(stduent.weight)
    print(stduent.books)
    print(stduent.address)

    print('patient data iserted successfully')



insert_patient_data(stduent1)

