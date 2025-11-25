from pydantic import BaseModel, Field
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

from app.config import config


class ModelConfig:

    draft_model = ChatOpenAI(
        # model="gpt-4o-mini",
        # model="gpt-4.1-mini",
        model="gpt-5-mini",
        temperature=0.5,
        api_key=config.openai_api_key,
    )


model_set = ModelConfig()


class DraftFormat(BaseModel):
    title: str = Field(description="포스팅 제목")
    draft: str = Field(description="글의 초안")


system_prompt = """너는 글쓰기 초안을 작성해주는 도우미입니다. 유저는 마케팅 또는 홍보 글을 블로그에 작성하려 한다. 유저의 요청을 받아서 글의 초안을 작성해줘.

만약 목적이랑 다른 메세지를 받았거나, 초안을 작성하기에 정보가 부족한 경우 적절한 피드백을 주고, 다시 시도해줘."""

user_prompt = """{message}"""


def draft_chain():
    model = model_set.draft_model
    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", system_prompt),
            ("user", user_prompt),
        ]
    )
    chain = prompt | model.with_structured_output(DraftFormat)
    return chain


if __name__ == "__main__":
    chain = draft_chain()
    result = chain.invoke({"message": "영화 트라이앵글에 대한 리뷰를 작성하고 싶어"})
    print(f"title: \n\n{result.title}\n\n")
    print(f"draft: \n\n{result.draft}")
