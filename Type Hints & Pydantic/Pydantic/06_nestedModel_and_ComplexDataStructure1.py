 #Nested models allow Pydantic to handle hierarchical or complex data structures cleanly.
from pydantic import BaseModel

class Address(BaseModel):
    street: str
    city: str

class UserProfile(BaseModel):
    name: str
    age: int
    email: str
    address: Address

address = Address(street="10 Rue de la Paix", city="Paris")
user = UserProfile(name="Emma Dubois", age=34, email="emma.dubois@example.fr", address=address)
print(user)

