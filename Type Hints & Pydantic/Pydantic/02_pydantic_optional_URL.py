#       Pydantic is a Python library that uses type annotations to perform runtime data validation, parsing, and serialization.
#In simple words:
#       Pydantic ensures that the data entering your application follows the structure and rules you define.

from pydantic import BaseModel,AnyUrl
from typing import List,Dict,Optional

class Student(BaseModel):       #1.Parent class for defining data models
    name:str
    linkedIn: AnyUrl
    books: List[str]
    address:Dict[str,str]
    
    hobbies: Optional[str] = None

#you can call it a dictionary / json formar

stduent_info={                   # 2.Attributes describing your data
    'name':'Mahim',
    'linkedIn':'http://linked.com/3423423',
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
    print(stduent.linkedIn)
    print(stduent.books)
    print(stduent.address)

    print('User data iserted successfully')



insert_patient_data(stduent1)

