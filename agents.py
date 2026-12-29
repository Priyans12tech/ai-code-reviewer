import os
from crewai import Agent, Task, Crew, LLM
from repo_reader import fetch_repo_code

# Apni Gemini API key yahan paste karo
os.environ["GEMINI_API_KEY"] = os.getenv("GEMINI_API_KEY", "")


llm = LLM(
    model="gemini/gemini-3.5-flash-lite",
    temperature=0.3
)

def review_repository(repo_url: str, api_key: str = None) -> tuple[str, str]:
    if api_key:
        os.environ["GEMINI_API_KEY"] = api_key

    code_content = fetch_repo_code(repo_url)
    if not code_content.strip():
        return "Is repo mein koi readable code files nahi mili.", ""

    bug_hunter = Agent(
        role="Senior Code & Security Reviewer",
        goal="Code mein bugs, security risks aur improvements dhundhna",
        backstory="Tum ek expert software engineer ho jo code padhkar galtiyan aur fixes batata hai.",
        llm=llm,
        verbose=False
    )

    doc_writer = Agent(
        role="Technical Documentation Writer",
        goal="Project ke liye clean README.md likhna",
        backstory="Tum complex code ko simple bhasha mein samjhakar perfect GitHub README likhte ho.",
        llm=llm,
        verbose=False
    )

    audit_task = Task(
        description=f"Is codebase ko check karo aur top bugs, security issues, aur code improvements ki bulleted list banao:\n\n{code_content}",
        expected_output="Bugs aur improvements ki markdown report.",
        agent=bug_hunter
    )

    readme_task = Task(
        description=f"Is codebase ke liye ek complete README.md likho (Overview, Features, Setup):\n\n{code_content}",
        expected_output="Complete README.md markdown format mein.",
        agent=doc_writer
    )

    crew = Crew(
        agents=[bug_hunter, doc_writer],
        tasks=[audit_task, readme_task],
        verbose=False
    )

    crew.kickoff()
    return str(audit_task.output), str(readme_task.output)
