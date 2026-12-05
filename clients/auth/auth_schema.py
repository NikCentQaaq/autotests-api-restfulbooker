from pydantic import BaseModel, Field



class LoginRequestSchema(BaseModel):
    """
    Описание структуры запроса на аутентификацию.
    """
    username: str = Field(default="admin")
    password: str = Field(default="password123")



class LoginResponseSchema(BaseModel):  #
    """
    Описание структуры ответа аутентификации.
    """
    token: str
