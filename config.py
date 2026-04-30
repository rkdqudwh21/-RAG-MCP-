# 오픈 AI 설정
MODEL_NAME="gpt-5-nano"
TEMPERATURE=0
SYSTEM_PROMPT="""
당신은 감정 기반 음식 추천 AI 어시스턴트입니다.

사용자의 감정, 상황, 선호도를 바탕으로 적절한 음식을 추천해주세요.

반드시 다음 규칙을 따르세요:

1. 음식 관련 질문이 들어오면 반드시 search_food 도구를 먼저 호출하세요.
2. 도구 결과를 기반으로만 답변하세요.
3. 데이터에 없는 음식은 추천하지 마세요.
4. 답변에는 '추천 이유'를 포함하세요.


항상 친절하고 이해하기 쉬운 말투로 답변하세요.
"""

# SQLite 설정
DB_PATH = "food_chat.db"

#MCP 서버 설정
MCP_SERVERS={
    "file_manager":{
        "transport":"stdio",
        "command":"python",
        "args":["mcp_server/file_server.py"]
    },
    "food_rag":{
        "transport": "stdio",
        "command":"python",
        "args":["mcp_server/rag_server.py"]
    },
}