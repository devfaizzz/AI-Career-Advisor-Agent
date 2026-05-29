"""Streamlit UI for AI Career Advisor Agent."""

import streamlit as st
from agent import run_agent

st.set_page_config(page_title="AI Career Advisor", page_icon="🎯")
st.title("🎯 AI Career Advisor Agent")
st.markdown("Enter your skills and target role to get a personalized career plan.")

# Input fields
user_skills = st.text_area("Your Current Skills", placeholder="e.g., Python, HTML, CSS, SQL")
target_role = st.text_input("Your Target Role", placeholder="e.g., AI Engineer")

# Generate button
if st.button("🚀 Generate Career Plan", use_container_width=True):
    if not user_skills.strip() or not target_role.strip():
        st.warning("Please fill in both fields.")
    else:
        with st.spinner("AI Agent is working... hang tight."):
            try:
                result = run_agent(user_skills, target_role)
                st.success("Done!")
                st.markdown("---")
                st.markdown(result)
            except Exception as e:
                st.error(f"Error: {e}")
