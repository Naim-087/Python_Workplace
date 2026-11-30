
from pydantic import BaseModel, EmailStr
from typing import Literal


class UserInfo(BaseModel):
    user_id: int
    username: str
    email: EmailStr


class Message(BaseModel):
    role: Literal["user", "assistant"]
    content: str


class Conversation(BaseModel):
    user: UserInfo
    messages: list[Message]


# Input data
conversation_data = {
    "user": {
        "user_id": "101",
        "username": "naimul",
        "email": "naim@example.com"
    },

    "messages": [
        {
            "role": "user",
            "content": "What is machine learning?"
        },
        {
            "role": "assistant",
            "content": "Machine learning is a branch of AI."
        }
    ]
}


# Validate nested data
conversation = Conversation(**conversation_data)

print(conversation)
print(conversation.user.username)
print(conversation.messages[0].content)
