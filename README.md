# AI Career Pathway Guidance

A Streamlit app that turns a career roadmap into a GfG-style, level-by-level
checklist — one pathway (e.g. AI/ML Engineer), broken into levels (0 → 5),
each level broken into categorized resources (Videos, Courses, Books, Guides,
Repos, Papers, Practice Projects), each with a checkbox you can tick off as
you complete it.

## Folder structure

```
topic-deep-dive/
├── .streamlit/
│   └── config.toml      # theme config
├── app.py                # Streamlit UI
├── engine.py              # pathway data + progress logic
├── requirements.txt
└── README.md
```

## Running locally

```bash
python -m venv venv
source venv/bin/activate      # venv\Scripts\activate on Windows
pip install -r requirements.txt
streamlit run app.py
```

Progress is stored locally in `progress.json` (auto-created on first checkbox
tick — not committed to git, add it to `.gitignore`).

## Adding / editing content

All content lives in `engine.py` inside the `PATHWAYS` dict. To add a resource,
add an entry to the relevant category list inside a level, using the `_r()`
helper:

```python
_r("unique_id", "Resource title", "Source / Author", "https://...")
```

To add a whole new pathway (career track), copy the shape of an existing
entry in `PATHWAYS` — `title`, `icon`, `tagline`, and a `levels` list.

## Currently included pathways

- AI / ML Engineer (Level 0 – Foundations → Level 5 – AI Working For You)
- Data Science / Analytics
- Backend Development
- Full Stack Development

## Notes

- Some external links (YouTube search links, older whitepapers) are best-effort
  and worth spot-checking/replacing with your preferred exact video/course link
  as you go — a few titles in the source material didn't have a single
  unambiguous canonical URL.
