"""LangChain Tool Calling Agent using Groq."""

import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, ToolMessage
from tools import skill_analyzer, roadmap_generator, project_recommender

load_dotenv()

# All tools the agent can use
tools = [skill_analyzer, roadmap_generator, project_recommender]

# Tool name -> function mapping
tool_map = {t.name: t for t in tools}

# LLM with tools bound
llm = ChatGroq(model="llama-3.3-70b-versatile", api_key=os.getenv("GROQ_API_KEY"))
llm_with_tools = llm.bind_tools(tools)


def run_agent(user_skills: str, target_role: str) -> str:
    """Run the agent — it decides which tools to call on its own."""

    user_msg = f"""You are an AI Career Advisor. Use ALL three tools to help me.

My Skills: {user_skills}
Target Role: {target_role}

Analyze my skills, create a roadmap, and suggest projects."""

    messages = [HumanMessage(content=user_msg)]

    # Loop until agent gives a final text response
    while True:
        response = llm_with_tools.invoke(messages)
        messages.append(response)

        if not response.tool_calls:
            break  # No more tools to call, we have the final answer

        # Execute each tool the agent requested
        for tc in response.tool_calls:
            result = tool_map[tc["name"]].invoke(tc["args"])
            messages.append(ToolMessage(content=str(result), tool_call_id=tc["id"]))

    return response.content
