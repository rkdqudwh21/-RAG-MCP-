import streamlit as st

st.title("🍽 감정 기반 음식 추천 챗봇")
st.subheader("MCP 기반 AI 음식 추천 어시스턴트")

st.header("기능")
st.markdown("""
- 감정과 상황 기반 음식 추천
- 음식 정보 검색(RAG/벡터 기반)
- 추천 결과 마크다운 저장
""")

st.header("사용 방법")
st.markdown("""            
1. 좌측 메뉴에서 "🗨감정 기반 음식 추천 챗봇 클릭"
2. 현재 감정이나 상황 입력하기
3. 추천 결과 확인 및 저장
""")