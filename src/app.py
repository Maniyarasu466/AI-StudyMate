
import streamlit as st

st.set_page_config(
    page_title="AI StudyMate",
    page_icon="📚",
    layout="wide"
)

st.title("📚 AI StudyMate")
st.write("Your AI-powered Learning Companion")
st.divider()

# Sidebar - PDF Upload
st.sidebar.header("📄 Upload Study Notes")

uploaded_file = st.sidebar.file_uploader(
    "Choose a PDF file",
    type=["pdf"]
)

if uploaded_file:
    st.sidebar.success(
        f"Uploaded: {uploaded_file.name}"
    )

    if st.sidebar.button("Process Document"):
        st.sidebar.info("Demo: Document processing will be connected later.")

else:
    st.sidebar.info("No PDF uploaded yet.")

# Main application tabs
chat_tab, summary_tab, quiz_tab, progress_tab = st.tabs([
    "💬 Chat Q&A",
    "📝 Summary",
    "❓ Quiz",
    "📊 Progress Dashboard"
])

# Chat Q&A
with chat_tab:
    st.header("Ask Your Study Questions")

    question = st.text_input(
        "Enter your question:",
        placeholder="Ask something about your PDF..."
    )

    if st.button("Ask AI"):
        if question:
            st.info("Demo answer: AI-generated answers will be connected later.")
            st.caption("Source page: Demo page 1")
        else:
            st.warning("Please enter a question.")

# Summary
with summary_tab:
    st.header("📖 Study Notes Summary")

    if st.button("Generate Summary"):
        st.write("This is a sample summary.")
        st.write("Actual PDF-based summaries will be added later.")

# Quiz
with quiz_tab:
    st.header("🧠 Practice Quiz")

    st.write("Sample Question 1:")
    answer = st.radio(
        "Which language is mainly used in AI StudyMate?",
        ["Java", "Python", "HTML", "C"]
    )

    if st.button("Submit Answer"):
        if answer == "Python":
            st.success("Correct answer!")
        else:
            st.error("Incorrect. Correct answer: Python")

# Progress Dashboard
with progress_tab:
    st.header("📊 Learning Progress")

    col1, col2, col3 = st.columns(3)

    col1.metric("Topics Covered", "5")
    col2.metric("Quiz Score", "80%")
    col3.metric("Weak Areas", "2")

    st.subheader("Topics Covered")
    st.write("- Python Basics")
    st.write("- Artificial Intelligence")
    st.write("- Data Structures")

    st.subheader("Areas to Improve")
    st.write("- Machine Learning Basics")
    st.write("- Database Concepts")

st.divider()
st.caption("AI StudyMate | Learn Smarter with AI")
