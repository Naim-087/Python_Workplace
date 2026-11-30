
from pydantic import BaseModel,Field,field_validator
from typing import List,Dict,Annotated

class Student(BaseModel):       
    name:str
    email:str
    books: List[str]

    @field_validator('email') #Email validation
    @classmethod
    def email_validator(cls, val):

        valid_domains = ['islamicbook.com']

        domain_name = val.split('@')[-1] #@ er porer tukun domain_name e split korse

        if domain_name not in valid_domains:
            raise ValueError('Not a valid domain')

    @field_validator('name') #Transformation
    @classmethod
    def transforma_name(cls , val):
        return val.upper()




#you can call it a dictionary / json formar

stduent_info={                   
    'name':'Mahim',
    'email':'mahim@islamicbook.com',
    'books':['Crucheder der Itihash','Fiqhul Akbar'],
    
}

# Unpack your dictionary
stduent1 =Student(**stduent_info)

#print stduent with object
def insert_patient_data(stduent :Student):

    print(stduent.name)
    print(stduent.email)
    print(stduent.books)
 

    print('User data iserted successfully')



insert_patient_data(stduent1)

