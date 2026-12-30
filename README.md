🤖 Multi-Agent GitHub Code Reviewer & Documentation Generator

An automated, multi-agent AI web application that clones any public GitHub repository, analyzes the codebase for bugs and security vulnerabilities, and generates a structured README.md file from scratch.
🔗 Live Demo: [https://ai-code-reviewer-xv8pqltldn3ws4l77fhror.streamlit.app/]

✨ Key Features

• Shallow Repository Ingestion: Uses GitPython (depth=1) to quickly clone repositories, filter out non-code directories (node_modules, .git, venv, __pycache__), and extract clean source files within token limits.
• Specialized AI Agents: Powered by CrewAI and Gemini 3.5 Flash Lite, splitting tasks between two dedicated agents:
	• Senior Code & Security Reviewer: Identifies logic bugs, security risks, and code quality improvements.
	• Technical Documentation Writer: Generates a clean, ready-to-use README.md with project overview, features, and setup instructions.
• Interactive Web Interface: Built with Streamlit, featuring separate tabs for the Security Audit and generated README, plus one-click Markdown downloads.

🛠️ Tech Stack

• Framework & Orchestration: CrewAI, Python 3.12
• LLM: Google Gemini (gemini-3.5-flash-lite)
• Repository Ingestion: GitPython
• Frontend & Deployment: Streamlit, Streamlit Community Cloud

📂 Project Structure

Show Code
Download diagram SVG

🚀 Local Setup & Installation

1. Clone the repository:bash
git clone https://github.com
cd ai-code-reviewer
Use code with caution.
2. Create and activate a virtual environment:bash
python -m venv venv
# Windows
.\venv\Scripts\Activate.ps1
# Mac/Linux
source venv/bin/activate
Use code with caution.
3. Install dependencies:bash
pip install -r requirements.txt
Use code with caution.
4. Set your Gemini API Key:powershell
# Windows PowerShell
$env:GEMINI_API_KEY="your_api_key_here"
Use code with caution.
5. Run the application:bash
streamlit run app.py
Use code with caution.

🧠 How It Works

1. Input: User pastes a public GitHub repository URL into the Streamlit interface.
2. Extraction: repo_reader.py performs a shallow clone, filters valid code extensions (.py, .js, .ts, .java, .cpp, etc.), chunks the codebase, and cleans up temporary storage.
3. Agent Execution: agents.py passes the extracted code sequentially to the Code Reviewer Agent and Documentation Writer Agent.
4. Output: Users inspect both Markdown reports in separate tabs and download them directly.
