import re

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5173", "http://localhost:5173"],
    allow_methods=["POST"],
    allow_headers=["Content-Type"],
)

# 국가별 수도 정보
CAPITALS = {
    "한국": "서울",
    "대한민국": "서울",
    "미국": "워싱턴 D.C.",
    "일본": "도쿄",
    "중국": "베이징",
}

# 태양계 행성 순서
PLANETS = {
    "수성": 1,
    "금성": 2,
    "지구": 3,
    "화성": 4,
    "목성": 5,
    "토성": 6,
    "천왕성": 7,
    "해왕성": 8,
}
# 국가별 화폐 단위 정보
CURRENCIES = {
    "한국": "원",
    "미국": "달러",
    "일본": "엔",
    "중국": "위안",
    "영국": "파운드",
}
# 수도 질문 형식
CAPITAL_QUESTION = re.compile(
    r"(대한민국|한국|미국|일본|중국)(?:\s*의)?\s*수도"
    r"(?:\s*[는가])?\s*(?:어디(?:야|예요|인가요|입니까|인지\s*알려\s*줘)?|"
    r"뭐(?:야|예요|죠)?|알려\s*줘)?\s*[?!.]*"
)


class Question(BaseModel):
    question: str


@app.post("/chat")
def chat(data: Question):
    question = data.question.strip()

    # 수도 질문 처리
    match = CAPITAL_QUESTION.fullmatch(question)
    if match:
        country = match.group(1)
        return {"answer": f"{CAPITALS[country]}입니다."}

    # 행성 질문 처리
    for planet, order in PLANETS.items():
        if planet in question:
            return {"answer": f"{order}번째 행성입니다."}

        # 화폐 질문 처리
    for country, currency in CURRENCIES.items():
        if country in question and ("화폐" in question or "통화" in question):
            return {"answer": f"{currency}입니다."}

    return {"answer": "해당 정보가 없습니다."}