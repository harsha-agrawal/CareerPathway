import os
import streamlit as st
import engine

st.title("✨ AI Path Architect")

if not os.environ.get("GROQ_API_KEY"):
    st.warning(
        "Set your free Groq API key as an environment variable.\n\n"
        "1. Get a key at https://console.groq.com/keys\n"
        "2. Run: `$env:GROQ_API_KEY = 'your-key'` (PowerShell)\n"
        "   or: `set GROQ_API_KEY=your-key` (CMD)\n"
        "3. Restart the app"
    )

goal = st.text_input("What career do you want to master?", placeholder="e.g., Quantum Computing")

if st.button("Generate AI Roadmap"):
    if not goal.strip():
        st.warning("Please enter a topic first.")
    else:
        st.session_state.pop("active_pathway_data", None)
        with st.spinner("Designing your professional curriculum..."):
            try:
                new_pathway = engine.generate_pathway_structure(goal)
                st.session_state.active_pathway_data = new_pathway
            except Exception as e:
                st.error(f"Generation failed: {e}")

# If a roadmap exists, render it using your existing UI components
if "active_pathway_data" in st.session_state:
    pathway = st.session_state.active_pathway_data
    
    st.markdown(f"## {pathway['icon']} {pathway['title']}")
    st.write(pathway['tagline'])
    
    for level in pathway['levels']:
        with st.expander(level['name']):
            st.write(level['summary'])
            # Render categories dynamically based on what the AI generated
            for cat, resources in level['resources'].items():
                st.subheader(cat.capitalize())
                for res in resources:
                    st.link_button(f"{res['title']} ({res['source']})", res['url'])