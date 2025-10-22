import streamlit as st
import requests

# --- Page Config ---
st.set_page_config(
    page_title="AI Productivity Agent",
    page_icon="🧠",
    layout="wide"
)

# --- Sidebar ---
st.sidebar.title("🧠 AI Productivity Agent")
st.sidebar.markdown("Select an agent and enter your prompt below.")

agent = st.sidebar.selectbox("Choose an agent:", ["Planner 🗓️", "Summarizer 📝", "Notetaker 🗒️"])
prompt = st.sidebar.text_area("Enter your prompt:", "Plan my day")

# --- Main Area ---
st.title("🚀 Agent Workspace")
st.markdown("Use the sidebar to select an agent and submit a prompt. The response will appear below.")

# --- Endpoint Mapping ---
endpoint_map = {
    "Planner 🗓️": "http://localhost:8000/plan",
    "Summarizer 📝": "http://localhost:8000/summarize",
    "Notetaker 🗒️": "http://localhost:8000/note"
}

# --- Run Agent ---
if st.sidebar.button("Run Agent"):
    endpoint = endpoint_map[agent]

    with st.spinner("Thinking..."):
        try:
            response = requests.post(endpoint, json={"prompt": prompt})
            result = response.json()

            st.success("✅ Agent Response")
            if "output" in result:
                if agent == "Planner 🗓️":
                    st.markdown(f"### 🗓️ Planner Output\n{result['output']}")
                elif agent == "Summarizer 📝":
                    st.markdown(f"### 📝 Summary\n{result['output']}")
                elif agent == "Notetaker 🗒️":
                    st.markdown(f"### 🗒️ Notes\n{result['output']}")
            else:
                st.json(result)
        except Exception as e:
            st.error(f"❌ Error: {e}")
