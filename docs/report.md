# AI Path Architect

## Final Project Report

---

### 1. Introduction

**AI Path Architect** is an AI-powered learning roadmap generator that creates personalized, structured career paths with curated resources. The application takes any career topic as input and generates a complete 5-level learning roadmap with resources spanning videos, courses, books, guides, repositories, papers, and projects.

### 2. Problem Statement

Self-learners face significant challenges when trying to master a new skill or career:

- **Information Overload**: The internet has millions of tutorials, courses, and articles. Without guidance, learners waste time jumping between random resources.
- **No Structured Path**: Most topics lack a clear progression from beginner to expert.
- **Outdated Roadmaps**: Static roadmaps on blogs and GitHub become stale quickly.
- **Decision Paralysis**: Beginners dont know what to learn first, second, or next.

### 3. Proposed Solution

AI Path Architect solves these problems by using a large language model (LLM) to dynamically generate structured learning roadmaps. The system:

1. Accepts any career or skill topic as input
2. Sends a carefully engineered prompt to an AI model
3. Receives a structured JSON response with 5 levels and 7 resource categories
4. Renders the roadmap in an interactive web interface

### 4. System Architecture

```
┌─────────────┐     HTTP/JSON      ┌──────────────┐
│  Streamlit   │ ◄──────────────► │   Groq API   │
│  Frontend    │                   │  (Llama 3.3) │
│  (app.py)    │                   │              │
└──────┬──────┘                   └──────────────┘
       │
       │ Python import
       │
┌──────┴──────┐
│  AI Engine   │
│ (engine.py)  │
└─────────────┘
```

**Components:**

| File | Purpose |
|------|---------|
| `app.py` | Streamlit frontend - input, rendering, error handling |
| `engine.py` | AI engine - prompt construction, API call, JSON parsing |
| `.env` | Stores the Groq API key (git-ignored) |
| `.env.example` | Template for the environment file |

### 5. Technology Stack

| Layer | Technology | Why |
|-------|-----------|-----|
| Language | Python 3.11+ | Rapid prototyping, rich AI ecosystem |
| Frontend | Streamlit | Quick UI development, built-in widgets |
| AI Model | Llama 3.3 70B (via Groq) | Free tier, fast inference (200-350 tok/s) |
| HTTP Client | httpx | Modern, reliable Python HTTP library |
| Config | python-dotenv | Secure API key management |

### 6. AI Model Selection

Several models were evaluated during development:

| Model | Provider | Issue |
|-------|----------|-------|
| qwen2.5-coder:latest (7B) | Ollama (local) | Timeout issues, poor JSON adherence |
| qwen3:8b | Ollama (local) | Returned incomplete levels |
| Llama 3.3 70B | Groq (cloud) | Selected - fast, free, follows instructions well |

**Groq** was chosen because:
- Free tier with no credit card required
- Extremely fast inference (200-350 tokens/second)
- Llama 3.3 70B follows complex instructions well
- OpenAI-compatible API format

### 7. Prompt Engineering

The prompt design went through several iterations:

**Iteration 1** - Simple instruction:
```
Create a learning roadmap for {topic}. Return JSON.
```
Result: Model ignored the topic, returned wrong JSON structure.

**Iteration 2** - Explicit schema:
```
Return JSON matching: {"title": "...", "levels": [...]}
```
Result: Model used wrong field names (title instead of name, topics instead of resources).

**Iteration 3** - Few-shot example (final):
```
Here is a correct example:
{"title": "Example", "levels": [{"name": "...", "resources": {...}}]}
Now generate for {topic} following this EXACT structure.
```
Result: Model followed the structure consistently with all 5 levels and 7 categories.

**Key findings:**
- System messages prevent topic drift
- Few-shot examples are essential for consistent JSON output
- Code-focused models (qwen2.5-coder) perform poorly on non-code tasks
- Explicit instructions like "EXACT structure" improve compliance

### 8. Error Handling

The engine handles multiple failure modes:

| Error | Handling |
|-------|----------|
| Missing API key | Clear error message with setup instructions |
| API timeout | 120-second timeout with httpx |
| Non-JSON response | Extracts first `{...}` block from raw output |
| JS comments in JSON | Strips `//` comment lines before parsing |
| Markdown fences | Removes ```json and ``` markers |
| Invalid JSON | Detailed error with position and raw output |

### 9. User Interface

The Streamlit UI provides:

- **Text Input**: Enter any career topic
- **Generate Button**: Triggers AI roadmap generation
- **Spinner**: Loading indicator during API call
- **Expandable Levels**: Click to expand/collapse each level
- **Summary Text**: Description of what each level covers
- **Resource Links**: Direct links to videos, courses, books, etc.
- **Warning/Error Messages**: Informative feedback for all error states
- **Dark Theme**: Custom dark theme with red accent color

### 10. Testing & Results

**Test Cases:**

| Topic | Levels Generated | Categories per Level | Response Time |
|-------|-----------------|---------------------|---------------|
| Web Development | 5 | 7 | ~3 seconds |
| Quantum Computing | 5 | 7 | ~4 seconds |
| Data Science | 5 | 7 | ~3 seconds |
| Cybersecurity | 5 | 7 | ~3 seconds |

All test topics produced valid, complete roadmaps with real resource URLs.

### 11. Challenges & Solutions

| Challenge | Solution |
|-----------|----------|
| Local Ollama models timed out | Switched to Groq cloud API |
| Model returned wrong JSON schema | Added few-shot example in prompt |
| Model included JS-style comments | Added comment stripping before parsing |
| Code model ignored user topic | Added system message enforcing topic adherence |
| Model abbreviated later levels | Explicit "all 5 levels" instruction in prompt |
| Windows console encoding errors | Write raw output to file instead of printing |

### 12. Future Scope

1. **User Accounts**: Save roadmaps per user with authentication
2. **Progress Tracking**: Mark resources as completed, track learning journey
3. **Resource Verification**: Community-driven validation of resource URLs
4. **Multi-language**: Generate roadmaps in different languages
5. **API Integration**: Fetch live data from YouTube, Coursera, GitHub APIs
6. **Export**: Download roadmaps as PDF or Notion pages
7. **Collaborative**: Share roadmaps with study groups

### 13. Conclusion

AI Path Architect demonstrates how LLMs can be effectively used to generate structured, personalized learning content. The key insight is that prompt engineering (especially few-shot examples) is critical for getting consistent, parseable output from AI models. The combination of Groq's fast inference with Llama 3.3 70B provides a responsive, free-to-use solution.

### 14. References

1. Groq API Documentation - https://console.groq.com/docs
2. Streamlit Documentation - https://docs.streamlit.io
3. Llama 3.3 Model Card - https://llama.meta.com
4. httpx Documentation - https://www.python-httpx.org
5. python-dotenv - https://github.com/theskumar/python-dotenv

---

**Submitted by:** [Your Name]
**Date:** July 2026
**Course:** [Course Name]
