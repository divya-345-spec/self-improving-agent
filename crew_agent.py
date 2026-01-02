from crewai import Agent, Task, Crew, LLM
from crewai.process import Process

# =========================
# DEFINE LOCAL OLLAMA LLM
# =========================
llm = LLM(
    model="ollama/tinyllama",
    base_url="http://localhost:11434"
)

# =========================
# AGENT 1: WRITER
# =========================
writer_agent = Agent(
    role="Sales Analyst",
    goal="Summarize weekly sales performance clearly and concisely.",
    backstory="You are an expert business analyst skilled at summarizing sales data.",
    llm=llm,
    verbose=True,
    allow_delegation=False
)

# =========================
# AGENT 2: CRITIC
# =========================
critic_agent = Agent(
    role="Quality Reviewer",
    goal="Evaluate the sales summary and ensure feedback is applied.",
    backstory="You are a strict reviewer who checks clarity, conciseness, and feedback usage.",
    llm=llm,
    verbose=True,
    allow_delegation=False
)

# =========================
# TASK 1: WRITE SUMMARY
# =========================
write_task = Task(
    description="""
You MUST directly write the sales summary now.

Do NOT say you are ready.
Do NOT acknowledge the task.
Do NOT ask questions.

Write the summary immediately.

Rules:
- One or two sentences only
- Mention revenue change clearly
- Plain English only
- Start writing the summary directly
""",
    expected_output="A short sales summary written immediately, without acknowledgements.",
    agent=writer_agent
)


# =========================
# TASK 2: REVIEW SUMMARY
# =========================
review_task = Task(
    description="""
Review the generated sales summary.
Give:
- A score from 0 to 10
- A short reason for the score
""",
    expected_output="A score and explanation.",
    agent=critic_agent
)

# =========================
# CREATE CREW
# =========================
crew = Crew(
    agents=[writer_agent, critic_agent],
    tasks=[write_task, review_task],
    process=Process.sequential
)

# =========================
# RUN CREW
# =========================
if __name__ == "__main__":
    result = crew.kickoff()

    # Detect bad / acknowledgement-style output
    if isinstance(result, str) and "ready" in result.lower():
        print("\n⚠️ Model returned acknowledgement instead of execution.")
        print("⚠️ This is a limitation of very small models.")

    print("\n✅ CrewAI execution completed:\n")
    print(result)

