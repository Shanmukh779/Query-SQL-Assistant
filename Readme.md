# About me
Hi, I’m Shanmukh, a final-year B.Tech student with a strong interest in backend engineering and applied AI systems. I built this project to demonstrate how AI can be integrated into real-world production workflows.

# Query-to-SQL Assistant

An AI powered tool that converts natural language 
questions into SQL queries and executes them on PostgreSQL.

## Tech Stack
- Python + Flask (Backend)
- PostgreSQL (Database)
- Anthropic Claude API (AI)
- HTML/CSS/JS (Frontend)

## Features
- Natural language to SQL conversion
- Real time query execution
- Clean modern UI
- Connection pooling

## Setup
1. Clone the repo
2. Create virtual environment: `python -m venv venv`
3. Activate: `.\venv\Scripts\activate`
4. Install dependencies: `pip install -r requirements.txt`
5. Create `.env` file with your credentials
6. Run: `python app.py`

## Usage
Open `http://localhost:5000` and ask questions like:
- "Show all CSE students"
- "Who has the highest marks?"
- "Count students per department"