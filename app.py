import streamlit as st
import subprocess
import json
import os

# -------------------------
# PAGE CONFIG
# -------------------------
st.set_page_config(
    page_title="Self-Improving Agent",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -------------------------
# SIDEBAR
# -------------------------
st.sidebar.title("⚙️ Agent Controls")

model = st.sidebar.selectbox(
    "🧠 Select Model",
    ["tinyllama", "gemma3:270m", "llama3:8b"]
)

st.sidebar.info(
    "• tinyllama → very fast, less accurate\n"
    "• gemma3 → balanced\n"
    "• llama3 → best quality (slower)"
)

# -------------------------
# MAIN TITLE
# -------------------------
st.markdown(
    """
    <h1 style='text-align: center;'>🤖 Self-Improving AI Agent</h1>
    <p style='text-align: center; color: gray;'>
    Local AI app using Ollama + Streamlit
    </p>
    """,
    unsafe_allow_html=True
)

st.markdown("---")

# -------------------------
# TASK INPUT
# -------------------------
st.subheader("📝 Enter your task")

task = st.text_area(
    "",
    placeholder="Example: How do I explain this project in an interview?",
    height=140
)

# -------------------------
# RUN BUTTON
# -------------------------
run_button = st.button("🚀 Run Agent")

# -------------------------
# RUN AGENT
# -------------------------
if run_button:
    if task.strip() == "":
        st.warning("Please enter a task.")
    else:
        st.info("🤖 Agent is running...")

        # 1️⃣ Save task
        with open("task_input.txt", "w", encoding="utf-8") as f:
            f.write(task)

        # 2️⃣ Save selected model
        with open("model.txt", "w", encoding="utf-8") as f:
            f.write(model)

        # 3️⃣ Run agent
        with st.spinner("Thinking..."):
            subprocess.run(["python", "agent.py"])

        # 4️⃣ Read output
        if os.path.exists("output.json"):
            with open("output.json", "r", encoding="utf-8") as f:
                data = json.load(f)

            st.success("✅ Agent completed successfully!")

            st.markdown("### 🤖 Agent Response")
            st.success(data.get("output", "No output"))

            with st.expander("🔧 Improvements Applied"):
                st.write(data.get("improvements_applied", []))

            with st.expander("📊 Performance Notes"):
                st.write(data.get("performance_notes", ""))

        else:
            st.error("❌ output.json not found.")

# -------------------------
# FOOTER
# -------------------------
st.markdown("---")
st.caption("Built with ❤️ using Streamlit + Ollama (Local AI)")
