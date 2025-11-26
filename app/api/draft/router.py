import time

from fastapi import APIRouter

from app.api.draft.schema import DraftRequest, DraftResponse
from app.llm.draft.chain import draft_chain


router = APIRouter()


@router.post("/draft")
def generate_draft(request: DraftRequest):
    chain = draft_chain()

    input_data = {
        "topic": request.topic,
        "target_audience": request.target_audience,
        "tone": request.tone,
        "additional_info": request.additional_info,
    }
    start_time = time.time()
    result = chain.invoke(input_data)
    end_time = time.time()
    print(f"time: {end_time - start_time} seconds")

    output_data = {
        "response": result.response,
        "title": result.title,
        "draft": result.draft,
    }
    return DraftResponse(**output_data)
