
#@dataclass is a decorator that auto-generates __init__, __repr__, and __eq__ from your class's type-annotated fields. 
# It's the standard way to model structured data in modern Python.

from dataclasses import dataclass

#Create dataclass
@dataclass
class User:
    id: int
    name : str
    email : str
    age : int

#create object

user1 = User(
    id=1,
    name="Ariful",
    email="arif@example.com",
    age=25
)

print(user1.name)
print(user1.age)

# What happened?

# Python automatically generated several useful methods, including:
#- __init__() – constructor.
#- __repr__() – readable object representation.
#- __eq__() – equality comparison.
# Without a dataclass, you would typically write much of this yourself.