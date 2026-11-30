# What is model_validator()?
# model_validator() is a Pydantic V2 decorator used to validate
#  or modify an entire model rather than just one field.
# from pydantic import BaseModel, model_validator

from pydantic import BaseModel,model_validator
from typing_extensions import Self

from pydantic import BaseModel, model_validator

class User(BaseModel):
    username: str
    password: str
    confirm_password: str

    @model_validator(mode='after')
    def passwords_match(self) ->Self:
        if self.password != self.confirm_password:
            raise ValueError("Passwords do not match")
        return self

User(username="@naim",password="a", confirm_password="b")
