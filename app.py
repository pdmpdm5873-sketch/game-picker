import streamlit as st
from games import questions
from recommend import recommend, reason

st.title("오늘 뭐 하지? 🎮")

answers = {}
for key in questions:
    q = questions[key]
    # q["text"]를 질문으로, q["options"]를 선택지로 st.radio를 만들고
    # 고른 값을 answers[key]에 저장하기
    answers[key] = st.radio(q["text"], q["options"])

if st.button("추천 받기"):
    for g in recommend(answers):
        # g["name"]은 st.subheader로, reason(g, answers)는 st.write로 보여주기
        st.subheader(g["name"])
        st.write(reason(g, answers))