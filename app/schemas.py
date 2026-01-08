from pydantic import BaseModel, Field
from uuid import UUID

class ArticleCreate(BaseModel):
    external_post_id: int = Field(gt=0)

class ArticleUpdate(BaseModel):
    title: str
    content: str

class ArticleResponse(BaseModel):
    id: UUID
    title: str
    content: str
    summary: str
    external_id: int

    class Config:
        orm_mode = True
