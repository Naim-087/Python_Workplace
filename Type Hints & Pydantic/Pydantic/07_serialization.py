# Serialization means converting a Pydantic model into a format that can be stored, transmitted, or used by another system.

# Pydantic provides two important methods:
# 1. model_dump() — converts a model into a Python dictionary.
# 2. model_dump_json() — converts a model into a JSON string.

from pydantic import BaseModel

class UserProfile(BaseModel):
    name: str
    age: int
    email: str

user = UserProfile(name="Luca Rossi", age=29, email="luca.rossi@example.it")
json_data = user.model_dump_json()
print(json_data)

