# app.py

import streamlit as st
from dotenv import load_dotenv
from crew import legal_assistant_crew

load_dotenv(override=True)

st.set_page_config(page_title="AI Legal Assistant", page_icon="🧠", layout="wide")

st.title("⚖️ Personal AI Legal Assistant")

st.warning(
    "⚠️ Disclaimer: This AI Legal Assistant is for educational and informational purposes only. "
    "It does NOT constitute legal advice or create a lawyer-client relationship. "
    "For legal decisions, consult a qualified advocate licensed in India."
)

st.markdown(
    "Enter a legal problem in plain English. This assistant will help you:\n"
    "- Understand the legal issue\n"
    "- Find applicable IPC sections\n"
    "- Retrieve matching precedent cases\n"
    "- Generate a formal legal document"
)

with st.form("legal_form"):
    user_input = st.text_area("📝 Describe your legal issue:", height=250)
    submitted = st.form_submit_button("🔍 Run Legal Assistant")

if submitted:
    if not user_input.strip():
        st.warning("Please enter a legal issue to analyze.")
    else:
        with st.spinner("🔎 Analyzing your case and preparing legal output..."):
            result = legal_assistant_crew.kickoff(inputs={"user_input": user_input})

        st.success("✅ Legal Assistant completed the workflow!")

        # Display final result
        st.subheader("📄 Final Output")
        st.markdown(result if isinstance(result, str) else str(result))
