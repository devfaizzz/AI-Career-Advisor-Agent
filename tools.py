"""Tools for the AI Career Advisor Agent."""

import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.tools import tool

load_dotenv()

# Shared LLM instance
llm = ChatGroq(model="llama-3.3-70b-versatile", api_key=os.getenv("GROQ_API_KEY"))


@tool
def skill_analyzer(user_skills: str) -> str:
    """Analyzes user's current skills and identifies gaps and recommended technologies."""
    prompt = f"""Analyze these skills: {user_skills}
    
Provide: 1) Current skills summary  2) Missing skills  3) Recommended technologies.
Keep it concise."""
    return llm.invoke(prompt).content


@tool
def roadmap_generator(target_role: str) -> str:
    """Generates a step-by-step learning roadmap for a target role."""
    prompt = f"""Create a step-by-step learning roadmap to become a {target_role}.
    
Give 6-8 numbered steps. For each step, mention what to learn and why.
Keep it practical."""
    return llm.invoke(prompt).content


@tool
def project_recommender(target_role: str) -> str:
    """Recommends 3-5 practical projects for a target role."""
    prompt = f"""Suggest 3-5 projects to build for becoming a {target_role}.
    
For each: project name, what to build, and skills it covers.
Order from beginner to advanced."""
    return llm.invoke(prompt).content
