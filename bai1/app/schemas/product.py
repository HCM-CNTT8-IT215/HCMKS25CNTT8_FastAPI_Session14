from pydantic import BaseModel, Field

class ProductCreate(BaseModel):
    name: str = Field(min_length=1)
    price: float = Field(gt=0)

class ProductUpdate(BaseModel):
    name: str = Field(min_length=1)
    price: float = Field(gt=0)

class ProductResponse(BaseModel):
    id: int
    name: str
    price: float

    class Config:
        from_attributes = True