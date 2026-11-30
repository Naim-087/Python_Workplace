#It allows you to write custom validation logic for individual fields in a Pydantic model.

# For AI engineering and software engineering, you can use it to:
# - Validate user inputs.
# - Clean and normalize text.
# - Validate ML model parameters.
# - Check email addresses and usernames.
# - Validate LLM-generated structured data.
# - Prevent invalid values from entering your application.

from pydantic import BaseModel, field_validator

class UserProfile(BaseModel):
    name: str
    age: int
    email: str

    @field_validator('age')
    def check_age(cls, value):
        if value < 18:
            raise ValueError('Age must be at least 18')
        return value

UserProfile(name="Noah Müller", age=17, email="noah.muller@example.com")

