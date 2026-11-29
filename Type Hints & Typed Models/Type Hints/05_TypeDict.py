from typing import TypedDict

class userProfile(TypedDict):
    name:str
    email:str
    age:int

def show_user(user : userProfile) ->str:
    return f"Name :{user['name']} <{user['email']}>"

print(show_user({"name" : "Nahid Hasan","email":"nahidhasan@gmail.com","age":23}))
