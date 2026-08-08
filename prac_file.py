from pydantic import BaseModel

class User(BaseModel):
    id: int
    name: str
    email: str
    is_active: bool = True
    
user = User(id="a", name="John Doe", email="john.doe@example.com")
print(user.id)