from pydantic import BaseModel, Field
from enum import Enum


class Tone(str, Enum):
    OFFICIAL = "공식적"
    FRIENDLY = "친근함"
    PROFESSIONAL = "전문적"
    CASUAL = "캐주얼"
    FORMAL = "격식있음"


class DraftRequest(BaseModel):
    """
    1. 제목과 본문을 유저가 직접 먼저 작성할수도 있고, 채팅을 통해 작성할 수도 있음
    2. 먼저 몇 가지 선택사항이나 주제같은 옵션을 주고, draft를 먼저 생성해 줄 수도 있음

    3. 두 가지 경우를 모두 가능하게 하면... 일단 2번으로 글쓰기 버튼 클릭했을 때 옵션을 주고, 옆에 "일단 시작하기" 버튼 클릭하면 1번으로 넘어가게 할 수도 있을듯

    4. 두 가지의 경우 모두 같은 형식으로,, 동작해야함
        - 1번 방식은 draft 없이 시작하는 느낌. 만약에 제목이나 본문을 작성하면 프론트쪽에서, , , 임시 저장중... 하면서 DB에 변경 내용을 전달해주고,
        - ai는 계속해서 draft를 관찰하는 방식으로 동작
        - ai가 제안을 해준걸 draft db에 반영하기 전에 프론트에 먼저 띄워주고, 그 때는 자동저장이 되면 안됨

    """

    topic: str = Field(description="주제 또는 카테고리")
    target_audience: str = Field(description="타겟 독자")
    tone: Tone = Field(description="글의 톤앤 매너")
    additional_info: str = Field(description="추가 요청사항")


class DraftResponse(BaseModel):
    response: str = Field(description="응답 메세지")
    title: str = Field(description="포스팅 제목")
    draft: str = Field(description="글의 초안")
