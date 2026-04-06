from pydantic import BaseModel

class PostSchema(BaseModel):
    userId: int
    id: int
    title: str
    body: str

class CommentSchema(BaseModel):
    postId: int
    id: int
    name: str
    email: str
    body: str

class UserSchema(BaseModel):
    id: int
    name: str
    username: str
    email: str