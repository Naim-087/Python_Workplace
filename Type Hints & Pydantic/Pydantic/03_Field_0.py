#       Pydantic is a Python library that uses type annotations to perform runtime data validation, parsing, and serialization.
#In simple words:
#       Pydantic ensures that the data entering your application follows the structure and rules you define.

from pydantic import BaseModel,AnyUrl,Field
from typing import List,Dict,Optional,Annotated


class Student(BaseModel): 
          
    name:Annotated[str,Field(max_length=20,title='Name of the patient',examples=['Naimul',"Mahim Islam"])] #Field
    linkedIn: AnyUrl
    books: List[str]
    address:Dict[str,str]

    
stduent_info={             
    'name':'Mahimul Islam chowdhury uddin khan',
    'linkedIn':'http://linked.com/3423423',
    'books':['Crucheder der Itihash','Fiqhul Akbar'],
    'address':{
            'email':'mahim@gmail.com',
            'phone':'043453443'
        }
    
}

# Unpack your dictionary
stduent1 = Student(**stduent_info)

#print stduent with object
def insert_patient_data(stduent :Student): #output will be erroer
    print(stduent.name)
    print(stduent.linkedIn)
    print(stduent.books)
    print(stduent.address)
    print('User data iserted successfully')

insert_patient_data(stduent1)

