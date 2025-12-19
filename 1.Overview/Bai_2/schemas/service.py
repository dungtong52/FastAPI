from pydantic import BaseModel

class WebService(BaseModel):
    id: int
    name: str
    description: str