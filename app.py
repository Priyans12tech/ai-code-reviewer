import streamlit as st
from agents import review_repository

st.set_page_config(page_title="AI Code Reviewer", page_icon="🤖", layout="wide")

st.title("🤖 Multi-Agent GitHub Code Reviewer")
st.write("Kisi bhi public GitHub repository ka link daalo—hamare AI Agents bugs dhundhenge aur README.md likhenge.")

with st.sidebar:
    st.header("⚙️ Settings")
    user_api_key = st.text_input("Gemini API Key (Optional)", type="password", help="Agar code mein key daali hai toh isey khali chhod sakte ho.")
    st.info("Built with CrewAI + Gemini 3.5 Flash Lite")

repo_url = st.text_input("GitHub Repository URL paste karo:", placeholder="https://github.com")

if st.button("🚀 Analyze Repository", type="primary"):
    if not repo_url.strip():
        st.warning("Pehle koi GitHub URL paste karo!")
    else:
        with st.spinner("AI Agents repository clone karke code check kar rahe hain (15–30 sec)..."):
            try:
                bugs_report, readme_content = review_repository(repo_url.strip(), user_api_key.strip() or None)
                
                tab1, tab2 = st.tabs(["🐛 Bugs & Security Audit", "📄 Generated README.md"])
                
                with tab1:
                    st.markdown(bugs_report)
                    st.download_button("⬇️ Download Audit Report", bugs_report, file_name="audit_report.md")
                
                with tab2:
                    st.markdown(readme_content)
                    st.download_button("⬇️ Download README.md", readme_content, file_name="README.md")
                    
                st.success("Analysis Complete!")
            except Exception as e:
                st.error(f"Error aaya: {e}")
