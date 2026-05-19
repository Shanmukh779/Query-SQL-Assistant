import os
import re

from anthropic import Anthropic
from dotenv import load_dotenv


load_dotenv()


def _extract_sql(text):
    fenced_match = re.search(r"```(?:sql)?\s*(.*?)```", text, re.IGNORECASE | re.DOTALL)
    if fenced_match:
        return fenced_match.group(1).strip()
    return text.strip()


def generate_sql(question):
    """Convert a natural-language question into a read-only SQL query."""
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        raise RuntimeError("ANTHROPIC_API_KEY is missing in .env")

    client = Anthropic(api_key=api_key)
    model = os.getenv("ANTHROPIC_MODEL", "claude-3-5-sonnet-latest")

    message = client.messages.create(
        model=model,
        max_tokens=500,
        temperature=0,
        system=(
            "You generate PostgreSQL SELECT queries only. "
            "Use the students table when relevant. "
            "Return only SQL, with no explanation or markdown."
        ),
        messages=[
            {
                "role": "user",
                "content": question,
            }
        ],
    )

    sql = _extract_sql(message.content[0].text)
    if not sql.lower().lstrip().startswith("select"):
        raise ValueError("Generated SQL was not a SELECT query")
    return sql.rstrip(";")
