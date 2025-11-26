from pydantic import BaseModel, Field


class DraftFormat(BaseModel):
    response: str = Field(description="응답 메세지")
    title: str = Field(description="포스팅 제목")
    draft: str = Field(description="글의 초안")
