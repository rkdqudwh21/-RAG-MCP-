# 🍽️ 감정 기반 음식 추천 AI 챗봇

## 📌 프로젝트 개요
사용자의 감정과 상황을 기반으로 적절한 음식을 추천하는 AI 챗봇입니다.  
LangChain Agent, RAG, MCP 구조를 활용하여 단순 챗봇이 아닌 기능형 AI 서비스를 구현했습니다.

---

## 🚀 주요 기능

- 감정 기반 음식 추천
- 음식 데이터 기반 RAG 검색
- MCP Tool을 통한 추천 결과 저장
- Streamlit 기반 웹 UI

---

## 🛠 기술 스택

- Python
- Streamlit
- LangChain
- OpenAI API
- Chroma (Vector DB)
- MCP (Tool Server)

---

## ⚙️ 실행 방법

```bash
pip install -r requirements.txt
streamlit run app.py