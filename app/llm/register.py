from langchain_openai import ChatOpenAI

from app.core.config import config


class ModelRegister:

    draft_model = ChatOpenAI(
        # model="gpt-4o-mini",
        model="gpt-4.1-mini",
        # model="gpt-5-mini",
        temperature=0.5,
        api_key=config.OPENAI_API_KEY,
    )


model_register = ModelRegister()
