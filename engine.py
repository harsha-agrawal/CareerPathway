"""
engine.py
---------
Backend logic + data for the AI Career Pathway Guidance app.

Holds:
- PATHWAYS: the full topic tree (career track -> levels -> categorized resources)
- Progress persistence (local JSON file, per-resource checkbox state)
- Helper functions used by app.py to render and compute progress
"""

import json
import os
from datetime import datetime

PROGRESS_FILE = os.path.join(os.path.dirname(__file__), "progress.json")

# ---------------------------------------------------------------------------
# Category metadata (icon + display order) — mirrors the GfG-style
# "Videos / Books / Repos / Papers / Guides / Courses" grouping
# ---------------------------------------------------------------------------
CATEGORY_META = {
    "videos":  {"label": "Videos",  "icon": "🎬"},
    "courses": {"label": "Courses", "icon": "🎓"},
    "books":   {"label": "Books",   "icon": "📚"},
    "guides":  {"label": "Guides",  "icon": "🧭"},
    "repos":   {"label": "Repos",   "icon": "💻"},
    "papers":  {"label": "Papers",  "icon": "📄"},
    "projects":{"label": "Practice Projects", "icon": "🛠️"},
}
CATEGORY_ORDER = ["videos", "courses", "books", "guides", "repos", "papers", "projects"]

# ---------------------------------------------------------------------------
# PATHWAYS
# Each pathway = a career track. Each track has ordered "levels" (0..N),
# each level has a title, one-line description, and resources grouped
# by category. Every resource has: id, title, source/author, url.
# ---------------------------------------------------------------------------

def _r(rid, title, source, url):
    return {"id": rid, "title": title, "source": source, "url": url}


PATHWAYS = {
    "ai_ml": {
        "title": "AI / ML Engineer",
        "icon": "🤖",
        "tagline": "From foundations to building agents that work for you.",
        "levels": [
            {
                "name": "Level 0 — Foundations",
                "summary": "Math, Python, and core ML concepts before touching any LLM.",
                "resources": {
                    "videos": [
                        _r("l0v1", "Andrej Karpathy — Neural Networks: Zero to Hero", "Karpathy",
                           "https://karpathy.ai/zero-to-hero.html"),
                    ],
                    "courses": [
                        _r("l0c1", "Machine Learning Specialization", "Andrew Ng / DeepLearning.AI",
                           "https://www.deeplearning.ai/courses/machine-learning-specialization/"),
                    ],
                    "books": [
                        _r("l0b1", "Understanding Deep Learning", "Simon Prince",
                           "https://udlbook.github.io/udlbook/"),
                    ],
                    "repos": [
                        _r("l0r1", "ML For Beginners", "Microsoft",
                           "https://github.com/microsoft/ML-For-Beginners"),
                    ],
                    "guides": [
                        _r("l0g1", "Made With ML", "Made With ML",
                           "https://madewithml.com/"),
                    ],
                },
            },
            {
                "name": "Level 1 — Using AI (Prompting & Tools)",
                "summary": "Learn to use LLMs effectively as a power-user before building on them.",
                "resources": {
                    "guides": [
                        _r("l1g1", "Prompt Engineering Guide", "DAIR.AI",
                           "https://www.promptingguide.ai/"),
                    ],
                    "courses": [
                        _r("l1c1", "ChatGPT Prompt Engineering for Developers", "DeepLearning.AI",
                           "https://www.deeplearning.ai/short-courses/chatgpt-prompt-engineering-for-developers/"),
                    ],
                    "repos": [
                        _r("l1r1", "Awesome Generative AI Guide", "aishwaryanr",
                           "https://github.com/aishwaryanr/awesome-generative-ai-guide"),
                    ],
                    "papers": [
                        _r("l1p1", "Chain-of-Thought Prompting", "Wei et al.",
                           "https://arxiv.org/abs/2201.11903"),
                    ],
                },
            },
            {
                "name": "Level 2 — Building With AI (LLM App Dev)",
                "summary": "RAG, embeddings, orchestration frameworks — building products on top of LLM APIs.",
                "resources": {
                    "videos": [
                        _r("l2v1", "Intro to Large Language Models", "Karpathy",
                           "https://www.youtube.com/watch?v=zjkBMFhNj_g"),
                    ],
                    "courses": [
                        _r("l2c1", "CS229: Machine Learning", "Stanford",
                           "https://cs229.stanford.edu/"),
                    ],
                    "repos": [
                        _r("l2r1", "Hands-On Large Language Models", "Jay Alammar & Maarten Grootendorst",
                           "https://github.com/HandsOnLLM/Hands-On-Large-Language-Models"),
                        _r("l2r2", "LLM Course", "Maxime Labonne",
                           "https://github.com/mlabonne/llm-course"),
                    ],
                    "papers": [
                        _r("l2p1", "Retrieval-Augmented Generation Survey", "Gao et al.",
                           "https://arxiv.org/abs/2312.10997"),
                    ],
                    "guides": [
                        _r("l2g1", "Designing Machine Learning Systems (companion repo)", "Chip Huyen",
                           "https://github.com/chiphuyen/dmls-book"),
                    ],
                },
            },
            {
                "name": "Level 3 — Understanding Internals",
                "summary": "How LLMs actually work under the hood — training, fine-tuning, architecture.",
                "resources": {
                    "videos": [
                        _r("l3v1", "Building LLMs from Scratch", "Stanford CS229 supplement",
                           "https://www.youtube.com/watch?v=9vM4p9NN0Ts"),
                    ],
                    "books": [
                        _r("l3b1", "Build a Large Language Model (From Scratch)", "Sebastian Raschka",
                           "https://www.manning.com/books/build-a-large-language-model-from-scratch"),
                    ],
                    "repos": [
                        _r("l3r1", "LLMs-from-scratch (code for the book)", "Sebastian Raschka",
                           "https://github.com/rasbt/LLMs-from-scratch"),
                    ],
                    "papers": [
                        _r("l3p1", "Toolformer", "Schick et al.",
                           "https://arxiv.org/abs/2302.04761"),
                    ],
                },
            },
            {
                "name": "Level 4 — Building Agents",
                "summary": "Agentic loops, tool use, memory, multi-agent systems, MCP.",
                "resources": {
                    "videos": [
                        _r("l4v1", "Agentic AI: A Progression", "Stanford",
                           "https://www.youtube.com/results?search_query=stanford+agentic+ai+a+progression"),
                        _r("l4v2", "Let's Build an Agent from Scratch", "Kwindla Hultman Kramer / community",
                           "https://www.youtube.com/results?search_query=let%27s+build+an+agent+from+scratch"),
                    ],
                    "guides": [
                        _r("l4g1", "How We Build Effective Agents", "Anthropic",
                           "https://www.anthropic.com/research/building-effective-agents"),
                        _r("l4g2", "Agents Whitepaper", "Google / Kaggle",
                           "https://www.kaggle.com/whitepaper-agents"),
                        _r("l4g3", "Agent Companion Whitepaper", "Google / Kaggle",
                           "https://www.kaggle.com/whitepaper-agent-companion"),
                        _r("l4g4", "A Practical Guide to Building Agents", "OpenAI",
                           "https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf"),
                    ],
                    "repos": [
                        _r("l4r1", "GenAI Agents", "NirDiamant",
                           "https://github.com/NirDiamant/GenAI_Agents"),
                        _r("l4r2", "AI Agents for Beginners", "Microsoft",
                           "https://github.com/microsoft/ai-agents-for-beginners"),
                    ],
                    "papers": [
                        _r("l4p1", "ReAct: Synergizing Reasoning and Acting", "Yao et al.",
                           "https://arxiv.org/abs/2210.03629"),
                        _r("l4p2", "Generative Agents", "Park et al.",
                           "https://arxiv.org/abs/2304.03442"),
                        _r("l4p3", "Tree of Thoughts", "Yao et al.",
                           "https://arxiv.org/abs/2305.10601"),
                        _r("l4p4", "Reflexion", "Shinn et al.",
                           "https://arxiv.org/abs/2303.11366"),
                    ],
                    "courses": [
                        _r("l4c1", "Hugging Face Agents Course", "Hugging Face",
                           "https://huggingface.co/learn/agents-course"),
                        _r("l4c2", "MCP: Build Rich-Context AI Apps with Anthropic", "DeepLearning.AI",
                           "https://www.deeplearning.ai/short-courses/mcp-build-rich-context-ai-apps-with-anthropic/"),
                    ],
                },
            },
            {
                "name": "Level 5 — AI Working For You",
                "summary": "Production agent systems, evaluation, and shipping AI that runs your workflows.",
                "resources": {
                    "guides": [
                        _r("l5g1", "Claude Code Best Practices", "Anthropic",
                           "https://www.anthropic.com/engineering/claude-code-best-practices"),
                    ],
                    "repos": [
                        _r("l5r1", "Awesome Generative AI Guide (production section)", "aishwaryanr",
                           "https://github.com/aishwaryanr/awesome-generative-ai-guide"),
                    ],
                    "books": [
                        _r("l5b1", "AI Engineering", "Chip Huyen",
                           "https://www.oreilly.com/library/view/ai-engineering/9781098166298/"),
                    ],
                    "projects": [
                        _r("l5pr1", "Ship an evaluation harness for your own agent", "Self-directed", ""),
                        _r("l5pr2", "Build a multi-tool agent with persistent memory", "Self-directed", ""),
                    ],
                },
            },
        ],
    },

    "data_science": {
        "title": "Data Science / Analytics",
        "icon": "📊",
        "tagline": "Statistics, EDA, storytelling with data, and applied ML.",
        "levels": [
            {
                "name": "Level 0 — Statistics & Python for DS",
                "summary": "Probability, statistics, pandas/numpy fluency.",
                "resources": {
                    "courses": [
                        _r("d0c1", "Statistics with Python Specialization", "University of Michigan / Coursera",
                           "https://www.coursera.org/specializations/statistics-with-python"),
                    ],
                    "repos": [
                        _r("d0r1", "Python Data Science Handbook", "Jake VanderPlas",
                           "https://github.com/jakevdp/PythonDataScienceHandbook"),
                    ],
                },
            },
            {
                "name": "Level 1 — EDA & Visualization",
                "summary": "Turning raw data into insight and communicating it clearly.",
                "resources": {
                    "guides": [
                        _r("d1g1", "Storytelling with Data", "Cole Nussbaumer Knaflic",
                           "https://www.storytellingwithdata.com/book"),
                    ],
                    "repos": [
                        _r("d1r1", "Data Science For Beginners", "Microsoft",
                           "https://github.com/microsoft/Data-Science-For-Beginners"),
                    ],
                },
            },
            {
                "name": "Level 2 — Applied ML for Analytics",
                "summary": "Regression, classification, clustering on real business problems.",
                "resources": {
                    "courses": [
                        _r("d2c1", "Machine Learning Specialization", "Andrew Ng / DeepLearning.AI",
                           "https://www.deeplearning.ai/courses/machine-learning-specialization/"),
                    ],
                    "repos": [
                        _r("d2r1", "Data Science Roadmap", "MrMimic",
                           "https://github.com/MrMimic/data-scientist-roadmap"),
                    ],
                },
            },
            {
                "name": "Level 3 — SQL, Pipelines & Dashboards",
                "summary": "Production-grade analytics: SQL depth, ETL, BI dashboards.",
                "resources": {
                    "guides": [
                        _r("d3g1", "Mode SQL Tutorial", "Mode Analytics",
                           "https://mode.com/sql-tutorial/"),
                    ],
                },
            },
        ],
    },

    "backend": {
        "title": "Backend Development",
        "icon": "🗄️",
        "tagline": "APIs, databases, auth, and systems that scale.",
        "levels": [
            {
                "name": "Level 0 — Core Backend Concepts",
                "summary": "HTTP, REST, databases, and one backend framework in depth.",
                "resources": {
                    "repos": [
                        _r("b0r1", "FastAPI Documentation", "FastAPI",
                           "https://fastapi.tiangolo.com/"),
                        _r("b0r2", "Backend Developer Roadmap", "roadmap.sh",
                           "https://roadmap.sh/backend"),
                    ],
                },
            },
            {
                "name": "Level 1 — Databases & Auth",
                "summary": "SQL vs NoSQL, indexing, JWT auth, role-based access.",
                "resources": {
                    "guides": [
                        _r("b1g1", "MongoDB Manual", "MongoDB",
                           "https://www.mongodb.com/docs/manual/"),
                    ],
                },
            },
            {
                "name": "Level 2 — System Design",
                "summary": "Scalability, caching, queues, and designing real systems.",
                "resources": {
                    "repos": [
                        _r("b2r1", "System Design Primer", "donnemartin",
                           "https://github.com/donnemartin/system-design-primer"),
                    ],
                },
            },
        ],
    },

    "fullstack": {
        "title": "Full Stack Development",
        "icon": "🧩",
        "tagline": "Frontend, backend, and everything that connects them.",
        "levels": [
            {
                "name": "Level 0 — Frontend Foundations",
                "summary": "HTML/CSS/JS fundamentals and React basics.",
                "resources": {
                    "repos": [
                        _r("f0r1", "Full Stack Open", "University of Helsinki",
                           "https://fullstackopen.com/en/"),
                    ],
                },
            },
            {
                "name": "Level 1 — Next.js & Full Stack Patterns",
                "summary": "App Router, server actions, SSR/SSG, real-time features.",
                "resources": {
                    "guides": [
                        _r("f1g1", "Next.js Documentation", "Vercel",
                           "https://nextjs.org/docs"),
                    ],
                },
            },
            {
                "name": "Level 2 — Shipping Full Products",
                "summary": "Deployment, monitoring, and end-to-end product ownership.",
                "resources": {
                    "repos": [
                        _r("f2r1", "Full Stack Developer Roadmap", "roadmap.sh",
                           "https://roadmap.sh/full-stack"),
                    ],
                },
            },
        ],
    },
}


# ---------------------------------------------------------------------------
# Progress persistence
# ---------------------------------------------------------------------------
def load_progress() -> dict:
    """Load completed-resource-id state from disk. Returns {} if no file yet."""
    if not os.path.exists(PROGRESS_FILE):
        return {}
    try:
        with open(PROGRESS_FILE, "r") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        return {}


def save_progress(progress: dict) -> None:
    progress["_last_updated"] = datetime.now().isoformat(timespec="seconds")
    with open(PROGRESS_FILE, "w") as f:
        json.dump(progress, f, indent=2)


def toggle_resource(progress: dict, resource_id: str) -> dict:
    progress[resource_id] = not progress.get(resource_id, False)
    save_progress(progress)
    return progress


def reset_progress() -> dict:
    empty = {}
    save_progress(empty)
    return empty


# ---------------------------------------------------------------------------
# Progress calculations
# ---------------------------------------------------------------------------
def all_resource_ids(level: dict) -> list:
    ids = []
    for cat in CATEGORY_ORDER:
        for res in level["resources"].get(cat, []):
            ids.append(res["id"])
    return ids


def level_progress(level: dict, progress: dict) -> tuple:
    ids = all_resource_ids(level)
    if not ids:
        return 0, 0
    done = sum(1 for i in ids if progress.get(i, False))
    return done, len(ids)


def pathway_progress(pathway_key: str, progress: dict) -> tuple:
    pathway = PATHWAYS[pathway_key]
    total_done, total_count = 0, 0
    for level in pathway["levels"]:
        done, count = level_progress(level, progress)
        total_done += done
        total_count += count
    return total_done, total_count
