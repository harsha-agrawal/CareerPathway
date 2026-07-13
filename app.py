import streamlit as st
import engine

# Industry Standard Configuration
st.set_page_config(
    page_title="Knowledge Navigator",
    page_icon="🧭",
    layout="centered"
)

st.title("🧭 Knowledge Navigator")
st.markdown("Enter a topic to generate a structured 5-step learning path.")

topic = st.text_input("", placeholder="e.g., Computer Vision, Quantum Mechanics...")

if st.button("Generate Roadmap", type="primary"):
    if not topic:
        st.warning("Please provide a topic to begin.")
    else:
        with st.spinner("Synthesizing learning path..."):
            try:
                # Logic call
                roadmap = engine.get_learning_path(topic)
                
                for i, step in enumerate(roadmap['steps']):
                    st.divider()
                    st.subheader(f"{i+1}. {step['milestone']}")
                    st.info(step['explanation'])
                    st.code(f"Search query: {step['search_query']}", language="bash")
            except Exception as e:
                st.error("Failed to generate. Please ensure Ollama is running.")