#       Pydantic is a Python library that uses type annotations to perform runtime data validation, parsing, and serialization.
#In simple words:
#       Pydantic ensures that the data entering your application follows the structure and rules you define.

from pydantic import BaseModel

class Patient(BaseModel):       #1.Parent class for defining data models
    name:str
    age:int
    weight:float

#you can call it a dictionary / json formar

patient_info={                   # 2.Attributes describing your data
    'name':'Mahim',
    'age':13,
    'weight':35.07
}

# Unpack your dictionary
patient1 = Patient(**patient_info)

#print patient with object
def insert_patient_data(patient : Patient):
    print(patient.name)
    print(patient.age)
    print(patient.weight)

    print('patient data iserted successfully')



insert_patient_data(patient1)

