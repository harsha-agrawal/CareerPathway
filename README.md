# AI Path Architect

An AI-powered learning roadmap generator that creates personalized, structured career paths with curated resources across multiple skill levels.

## Demo

![Demo](demo/video.mp4)

## Features

- **AI-Generated Roadmaps**: Enter any career topic and get a structured 5-level learning path
- **Curated Resources**: Videos, courses, books, guides, repos, papers, and projects for each level
- **Interactive UI**: Expandable levels with direct links to learning resources
- **Dark Theme**: Modern, sleek interface built with Streamlit
- **Free to Use**: Powered by Groq's free API tier (no credit card required)

## Tech Stack

| Component | Technology |
|-----------|------------|
| Frontend | Streamlit |
| AI Model | Llama 3.3 70B (via Groq) |
| HTTP Client | httpx |
| Language | Python 3.11+ |

## Project Structure

```
topic-deep-dive/
├── app.py              # Streamlit frontend
├── engine.py           # AI engine (Groq API integration)
├── requirements.txt    # Python dependencies
├── .env.example        # Environment variable template
├── .gitignore
├── README.md
├── docs/
│   ├── report.md       # Final project report
│   └── presentation.pptx
└── demo/
    └── video.mp4       # Demo video
```

## Setup & Installation

### Prerequisites

- Python 3.11 or higher
- A free Groq API key ([get one here](https://console.groq.com/keys))

### Steps

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/topic-deep-dive.git
   cd topic-deep-dive
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   venv\Scripts\activate        # Windows
   source venv/bin/activate     # macOS/Linux
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up your API key**

   Copy the example env file and add your Groq API key:
   ```bash
   cp .env.example .env
   ```
   Open `.env` and replace `your-groq-api-key-here` with your actual key.

   **Alternative** - set it as an environment variable:
   ```bash
   # PowerShell
   $env:GROQ_API_KEY = "your-key"

   # CMD
   set GROQ_API_KEY=your-key

   # macOS/Linux
   export GROQ_API_KEY="your-key"
   ```

5. **Run the app**
   ```bash
   streamlit run app.py
   ```

6. Open [http://localhost:8501](http://localhost:8501) in your browser.

## How It Works

1. User enters a career topic (e.g., "Quantum Computing", "Web Development")
2. The app sends a structured prompt to Groq's Llama 3.3 70B model
3. The AI generates a complete 5-level roadmap as structured JSON
4. The frontend parses and renders the roadmap with expandable levels
5. Each level shows curated resources with direct links

## Environment Variables

| Variable | Required | Description |
|----------|----------|-------------|
| `GROQ_API_KEY` | Yes | Your Groq API key (free at [console.groq.com](https://console.groq.com/keys)) |

## License

MIT
