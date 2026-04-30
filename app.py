import streamlit as st

#페이지 정의
index_page = st.Page("pages/index_page.py",title="홈",icon="🏠")
chat_page = st.Page("pages/chat_page.py",title="감정 기반 음식 추천 챗봇",icon="🗨")

pg= st.navigation([index_page, chat_page])

pg.run()