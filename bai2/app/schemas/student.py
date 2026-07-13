from pydantic import BaseModel, Field, EmailStr


class StudentCreate(BaseModel):
    full_name: str = Field(..., min_length=1)
    email: EmailStr
    major: str = Field(..., min_length=1)
    gpa: float = Field(..., ge=0, le=4)


class StudentResponse(BaseModel):
    id: int
    full_name: str
    email: EmailStr
    major: str
    gpa: float

    class Config:
        from_attributes = True