from pathlib import Path
from mcp.server.fastmcp import FastMCP
from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent

mcp=FastMCP("food-rag-server")

#벡터스토어 초기화
embedding_model = OpenAIEmbeddings(model="text-embedding-3-small")

vector_store=Chroma(
    persist_directory=str(BASE_DIR / "vector_store" / "food_db"),
    embedding_function=embedding_model
)

@mcp.tool('search_food', description="음식 정보를 벡터 검색으로 조회합니다. source_type: Structured Data, Unstructured Data, all 지원")
def search_food(query: str, source_type: str = "all", k: int = 3):
    """음식 RAG 검색(정형/비정형 데이터 지원)

    source_type 선택 가이드:
    ● "Structured Data" -> 음식명, 카테고리, 추천 상황, 감정 태그 (정형 데이터)
    ● "Unstructured Data" -> 상세 설명, 추천 이유, 특징, 주의 사항 (비정형 데이터)
    ● "all" -> 전체 데이터 
    
    사용 예시:
    ● "불안할 때 먹기 좋은 음식" -> source_type="all"
    ● "스트레스 받을 때 매운 음식 추천" -> source_type="Unstructured Data"
    ● "가볍게 먹을 수 있는 한식" ->  source_type="Structured Data"

    Args:
        query: 감정, 상황, 음식명, 키워드
        source_type: Structured Data/Unstructured Data/ all
        k: 결과 개수
    """
    #필터 설정
    if source_type == "all":
        filter_dict=None
    else:
        filter_dict={"source_type":source_type}

    #retriever 객체 생성
    retriever = vector_store.as_retriever(
        search_type="mmr",
        search_kwargs={
            "k":k,                     
            "fetch_k": 15,             
            "lambda_mult": 0.6,        
            "filter":filter_dict       
        }
    )

    # 검색 실행
    results= retriever.invoke(query)
    if not results:
        return "검색 결과가 없습니다."
    
    return "\n\n".join([doc.page_content for doc in results])

# MCP 서버 실행
if __name__ == "__main__":
    mcp.run(transport="stdio")