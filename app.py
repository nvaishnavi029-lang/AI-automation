import streamlit as st
from agent import agent_answer

st.set_page_config(page_title="Power Optimization Agent", layout="wide")

st.title("⚡ Power Optimization Agentic Bot")

st.write(
"""
Ask questions about electricity usage, power factor, load types,
reactive power, CO2 emissions, and power optimization.
"""
)

question = st.text_input("Enter your question")

if st.button("Analyze"):

    if question:

        with st.spinner("Analyzing dataset..."):

            result, reasoning = agent_answer(question)

        st.subheader("📊 Final Answer")

        st.success(result)

        st.subheader("🧠 Data Analysis Reasoning")

        st.write(reasoning)