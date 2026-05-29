# 🎯 AI Career Advisor Agent

An AI-powered career advisor that analyzes your skills and career goals to provide personalized guidance using LangChain and Google Gemini 2.5 Flash.

## What It Does

- **Skill Gap Analysis** — Identifies what you know and what you're missing
- **Learning Roadmap** — Step-by-step plan to reach your target role
- **Project Recommendations** — Practical projects to build your portfolio
- **Career Advice** — Final AI-generated career guidance

## Tech Stack

- Python
- LangChain (Tool Calling Agent)
- Google Gemini 2.5 Flash
- Streamlit
- python-dotenv

## Project Structure

```
ai_career_agent/
├── app.py              # Streamlit UI
├── agent.py            # LangChain agent setup
├── tools.py            # AI tools (skill analyzer, roadmap, projects)
├── requirements.txt    # Python dependencies
├── .env                # API key (not committed to git)
└── README.md           # This file
```

## Setup & Installation

### 1. Clone the repository

```bash
git clone <your-repo-url>
cd ai_career_agent
```

### 2. Create a virtual environment

```bash
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set up your API key

Get a free API key from [Google AI Studio](https://aistudio.google.com/apikey).

Open the `.env` file and replace the placeholder:

```
GOOGLE_API_KEY=your_actual_api_key_here
```

### 5. Run the application

```bash
streamlit run app.py
```

The app will open at `http://localhost:8501`.

## How to Use

1. Enter your current skills (comma-separated)
2. Enter your target role (e.g., "AI Engineer")
3. Click **"Generate Career Plan"**
4. Wait for the AI agent to analyze and generate your plan

## How It Works

The app uses a **LangChain Tool Calling Agent** powered by **Gemini 2.5 Flash**. When you submit your details:

1. The agent reads your skills and target role
2. It decides which tools to call (it uses all three)
3. **Skill Analyzer** — Analyzes your current skills and finds gaps
4. **Roadmap Generator** — Creates a learning path for your target role
5. **Project Recommender** — Suggests projects to build
6. The agent combines all results and gives you a final career plan

## License

This project is for educational purposes.
