import json
import random
from pathlib import Path

import streamlit as st

st.set_page_config(page_title="Unexpected History Trivia", page_icon="📚")

st.title("📚 Unexpected History Trivia")
st.write("Choose an answer and see if this surprising historical event is familiar to you.")

questions_file = Path(__file__).with_name("trivia_questions.json")

try:
    questions_bank = json.loads(questions_file.read_text(encoding="utf-8"))
except FileNotFoundError:
    st.error("Could not find `trivia_questions.json`. Please add the question bank file.")
    st.stop()
except json.JSONDecodeError:
    st.error("`trivia_questions.json` is not valid JSON. Please fix the file format.")
    st.stop()

if not questions_bank:
    st.error("The question bank is empty. Add at least one trivia question.")
    st.stop()

if "question_index" not in st.session_state:
    st.session_state.question_index = random.randrange(len(questions_bank))

if st.button("Try another question"):
    st.session_state.question_index = random.randrange(len(questions_bank))
    st.rerun()

question_data = questions_bank[st.session_state.question_index]

st.subheader("Trivia Question")
st.write(question_data["question"])

selected_option = st.radio(
    "Select your answer:",
    question_data["options"],
    index=None,
    key=f"answer_{st.session_state.question_index}",
)

if selected_option:
    if selected_option == question_data["correct_answer"]:
        st.success(f"Correct! The answer is {question_data['correct_answer']}.")
    else:
        st.error(f"Not quite. The correct answer is **{question_data['correct_answer']}**.")

    st.markdown(f"**Context:** {question_data['context']}")
    st.markdown(
        f"Credible source: [{question_data['source_label']}]({question_data['source_url']})"
    )
