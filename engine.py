import json
import os
from dotenv import load_dotenv
import httpx

load_dotenv()

GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"
GROQ_KEY = os.environ.get("GROQ_API_KEY", "")
MODEL = "llama-3.3-70b-versatile"

SYSTEM_MSG = (
    "You are a learning roadmap generator. "
    "You MUST base your response entirely on the user's requested topic. "
    "Never substitute a different topic. "
    "Return ONLY valid JSON with no markdown, no comments, no extra text."
)

PROMPT_TEMPLATE = (
    "Create a detailed learning roadmap for: {goal}\n\n"
    "Structure it into exactly 5 levels (Level 0 = beginner, Level 4 = expert).\n"
    "Each level MUST have a 'name', 'summary', and 'resources'.\n"
    "'resources' MUST be an object with these exact keys: "
    "videos, courses, books, guides, repos, papers, projects.\n"
    "Each key contains an array of objects with 'title', 'source', 'url'.\n\n"
    "IMPORTANT: Follow this EXACT structure. Here is a correct example:\n"
    '{{"title": "Example Roadmap", "icon": "rocket", "tagline": "Learn example", '
    '"levels": [{{'
    '"name": "Level 0: Basics", '
    '"summary": "Introduction to the fundamentals.", '
    '"resources": {{'
    '"videos": [{{"title": "Intro Video", "source": "YouTube", "url": "https://example.com"}}], '
    '"courses": [{{"title": "Intro Course", "source": "Coursera", "url": "https://example.com"}}], '
    '"books": [{{"title": "Intro Book", "source": "Amazon", "url": "https://example.com"}}], '
    '"guides": [{{"title": "Quick Guide", "source": "Blog", "url": "https://example.com"}}], '
    '"repos": [{{"title": "Starter Repo", "source": "GitHub", "url": "https://example.com"}}], '
    '"papers": [], '
    '"projects": [{{"title": "Hello World", "source": "Project", "url": "https://example.com"}}]'
    '}}}}]}}\n\n'
    "Now generate the full roadmap for '{goal}' following the EXACT structure above."
    " Use real, well-known resources with real URLs. Return ONLY the JSON object."
)


def generate_pathway_structure(goal):
    if not GROQ_KEY:
        raise ValueError(
            "GROQ_API_KEY not set. Get a free key at https://console.groq.com/keys "
            "then set it as an environment variable."
        )
    resp = httpx.post(
        GROQ_URL,
        headers={"Authorization": f"Bearer {GROQ_KEY}"},
        json={
            "model": MODEL,
            "messages": [
                {"role": "system", "content": SYSTEM_MSG},
                {"role": "user", "content": PROMPT_TEMPLATE.format(goal=goal)},
            ],
            "temperature": 0.7,
        },
        timeout=120,
    )
    resp.raise_for_status()
    raw = resp.json()["choices"][0]["message"]["content"]
    raw = raw.replace("```json", "").replace("```", "").strip()
    raw = "\n".join(
        line for line in raw.splitlines() if not line.strip().startswith("//")
    )
    # Extract the JSON object even if the model wraps it in extra text
    start = raw.find("{")
    end = raw.rfind("}") + 1
    if start == -1 or end == 0:
        raise ValueError(f"No JSON found in AI response:\n{raw}")
    raw = raw[start:end]
    try:
        return json.loads(raw)
    except json.JSONDecodeError as e:
        raise ValueError(f"AI returned invalid JSON at pos {e.pos}: {e.msg}\n\nRaw output:\n{raw}")