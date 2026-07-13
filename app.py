"""
app.py
------
AI Career Pathway Guidance — a GfG-style, level-by-level roadmap app.

Run with:  streamlit run app.py
"""

import streamlit as st
from engine import (
    PATHWAYS,
    CATEGORY_META,
    CATEGORY_ORDER,
    load_progress,
    toggle_resource,
    reset_progress,
    level_progress,
    pathway_progress,
    all_resource_ids,
)

# ---------------------------------------------------------------------------
# Page config
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="AI Career Pathway Guidance",
    page_icon="🧭",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------------------------------------------------------------------------
# Custom CSS — GfG-style cards, red accent theme (matches the reference PDF)
# ---------------------------------------------------------------------------
st.markdown("""
<style>
    .stApp { background-color: #0e1117; }

    .hero {
        background: #14161c;
        border: 1px solid #262a34;
        border-radius: 14px;
        padding: 28px 32px;
        margin-bottom: 22px;
    }
    .hero h1 { margin: 0 0 6px 0; font-size: 1.9rem; }
    .hero p { margin: 0; color: #9aa0ab; font-size: 0.95rem; }

    .level-card {
        background: #14161c;
        border: 1px solid #262a34;
        border-left: 4px solid #e11d3c;
        border-radius: 10px;
        padding: 18px 22px;
        margin-bottom: 16px;
    }
    .level-title { font-size: 1.15rem; font-weight: 700; margin-bottom: 2px; }
    .level-summary { color: #9aa0ab; font-size: 0.9rem; margin-bottom: 10px; }

    .cat-badge {
        display: inline-block;
        background: #e11d3c;
        color: white;
        font-size: 0.72rem;
        font-weight: 700;
        border-radius: 999px;
        padding: 2px 10px;
        margin-right: 8px;
    }
    .cat-header {
        font-weight: 700;
        margin-top: 14px;
        margin-bottom: 6px;
        font-size: 0.92rem;
    }
    a.res-link { color: #eaeaea; text-decoration: none; }
    a.res-link:hover { color: #e11d3c; text-decoration: underline; }
    .res-source { color: #6b7280; font-size: 0.82rem; }

    .sidebar-track-btn { margin-bottom: 4px; }
</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------------------------------
# State
# ---------------------------------------------------------------------------
if "progress" not in st.session_state:
    st.session_state.progress = load_progress()
if "active_pathway" not in st.session_state:
    st.session_state.active_pathway = "ai_ml"

progress = st.session_state.progress

# ---------------------------------------------------------------------------
# Sidebar — pathway switcher + overall stats
# ---------------------------------------------------------------------------
with st.sidebar:
    st.markdown("### 🧭 Career Pathways")
    for key, pw in PATHWAYS.items():
        done, total = pathway_progress(key, progress)
        pct = int(100 * done / total) if total else 0
        label = f"{pw['icon']} {pw['title']}  ·  {pct}%"
        if st.button(label, key=f"nav_{key}", use_container_width=True):
            st.session_state.active_pathway = key

    st.divider()
    active = st.session_state.active_pathway
    done, total = pathway_progress(active, progress)
    st.markdown(f"**{PATHWAYS[active]['title']} progress**")
    st.progress(done / total if total else 0)
    st.caption(f"{done} / {total} resources completed")

    st.divider()
    if st.button("🔄 Reset all progress", use_container_width=True):
        st.session_state.progress = reset_progress()
        st.rerun()

# ---------------------------------------------------------------------------
# Main — hero header
# ---------------------------------------------------------------------------
pathway = PATHWAYS[st.session_state.active_pathway]

st.markdown(f"""
<div class="hero">
    <h1>{pathway['icon']} {pathway['title']}</h1>
    <p>{pathway['tagline']}</p>
</div>
""", unsafe_allow_html=True)

# ---------------------------------------------------------------------------
# Levels — repetitive, GfG-style divisions, each expandable
# ---------------------------------------------------------------------------
for idx, level in enumerate(pathway["levels"]):
    done, total = level_progress(level, progress)
    pct = int(100 * done / total) if total else 0

    with st.expander(f"{level['name']}   ·   {done}/{total} done ({pct}%)", expanded=(idx == 0)):
        st.markdown(f"<div class='level-summary'>{level['summary']}</div>", unsafe_allow_html=True)
        st.progress(done / total if total else 0)

        for cat in CATEGORY_ORDER:
            resources = level["resources"].get(cat, [])
            if not resources:
                continue
            meta = CATEGORY_META[cat]
            st.markdown(
                f"<div class='cat-header'>{meta['icon']} {meta['label']}</div>",
                unsafe_allow_html=True,
            )
            for res in resources:
                c1, c2 = st.columns([0.06, 0.94])
                with c1:
                    checked = st.checkbox(
                        "done",
                        value=progress.get(res["id"], False),
                        key=f"chk_{res['id']}",
                        label_visibility="collapsed",
                    )
                    if checked != progress.get(res["id"], False):
                        st.session_state.progress = toggle_resource(progress, res["id"])
                        st.rerun()
                with c2:
                    if res["url"]:
                        st.markdown(
                            f"<a class='res-link' href='{res['url']}' target='_blank'>{res['title']}</a> "
                            f"<span class='res-source'>— {res['source']}</span>",
                            unsafe_allow_html=True,
                        )
                    else:
                        st.markdown(
                            f"**{res['title']}** <span class='res-source'>— {res['source']}</span>",
                            unsafe_allow_html=True,
                        )

st.caption("Tip: check off a resource once you've genuinely worked through it — the progress bars only mean something if you're honest with them.")
