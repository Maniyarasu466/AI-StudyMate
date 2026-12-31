import streamlit as st

from modules.pdf_processor import extract_text_from_pdf
from modules.chunking import create_chunks
from modules.embeddings import generate_embeddings
from modules.vector_store import store_chunks
from modules.rag import answer_question
from modules.summary import generate_summary
from modules.quiz import generate_quiz
from modules.progress import create_database, save_score, get_progress


st.set_page_config(
    page_title="AI StudyMate",
    page_icon="📚",
    layout="wide"
)

st.title("📚 AI StudyMate")
st.write("Your AI-powered Learning Companion")
st.divider()

# Initialize session state
if "processed" not in st.session_state:
    st.session_state.processed = False

# Sidebar PDF upload
st.sidebar.header("📂 Upload Study Notes")

uploaded_file = st.sidebar.file_uploader(
    "Choose a PDF file",
    type=["pdf"]
)

if uploaded_file:
    st.sidebar.success(f"Uploaded: {uploaded_file.name}")

    if st.sidebar.button("Process Document"):
        with st.spinner("Processing your PDF..."):
            pages = extract_text_from_pdf(uploaded_file)
            chunks = create_chunks(pages)
            embeddings = generate_embeddings(chunks)
            store_chunks(chunks, embeddings)

            st.session_state.pages = pages
            st.session_state.processed = True

        st.sidebar.success("PDF processed successfully!")

# Create tabs
chat_tab, summary_tab, quiz_tab, progress_tab = st.tabs([
    "💬 Chat Q&A",
    "📄 Summary",
    "🧠 Quiz",
    "📊 Progress"
])

# Chat Q&A
with chat_tab:
    st.header("Ask Your Study Questions")

    question = st.text_input("Enter your question:")

    if st.button("Ask AI"):
        if not st.session_state.processed:
            st.warning("Please upload and process a PDF first.")
        elif question:
            answer = answer_question(question)
            st.write(answer)
        else:
            st.warning("Please enter a question.")

# Summary
with summary_tab:
    st.header("📄 Study Notes Summary")

    if st.button("Generate Summary"):
        if st.session_state.processed:
            summary = generate_summary(st.session_state.pages)
            st.write(summary)
        else:
            st.warning("Please upload and process a PDF first.")

# Quiz
with quiz_tab:
    st.header("🧠 Practice Quiz")

    questions = generate_quiz()
    answers = []

    for index, item in enumerate(questions):
        st.write(f"**Question {index + 1}: {item['question']}**")

        selected = st.radio(
            "Choose your answer:",
            item["options"],
            key=f"quiz_{index}"
        )
        answers.append(selected)

    if st.button("Submit Quiz"):
        score = 0

        for index, item in enumerate(questions):
            if answers[index] == item["answer"]:
                score += 1

        create_database()
        save_score(
            "Student",
            "Data Structures",
            score,
            len(questions)
        )

        st.success(
            f"Your score: {score}/{len(questions)}"
        )

# Progress Dashboard
with progress_tab:
    st.header("📊 Learning Progress")

    create_database()
    records = get_progress()

    if records:
        for record in records:
            st.write(f"Student: {record[1]}")
            st.write(f"Topic: {record[2]}")
            st.write(f"Score: {record[3]}/{record[4]}")
    else:
        st.info("No quiz progress recorded yet.")

st.divider()
st.caption("AI StudyMate | Learn Smarter with AI")