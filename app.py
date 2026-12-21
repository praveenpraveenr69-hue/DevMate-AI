
import streamlit as st
from analyzer import analyze_code
from ai_reviewer import get_ai_review

# Page configuration
st.set_page_config(
    page_title="DevMate AI",
    page_icon="🤖",
    layout="wide"
)

# Main heading
st.title("🤖 DevMate AI")
st.subheader("Intelligent Code Reviewer & Debugging Assistant")

st.write(
    "Analyze Python code, identify common issues, "
    "and get AI-powered suggestions."
)

st.info(
    "Your code is analyzed as text. "
    "DevMate AI does not execute submitted code."
)

# Sidebar settings
with st.sidebar:
    st.title("⚙️ Settings")

    api_key = st.text_input(
        "Gemini API Key",
        type="password",
        placeholder="Enter your API key"
    )

    st.divider()
    st.subheader("Features")
    st.write("✅ Syntax error detection")
    st.write("✅ Security warnings")
    st.write("✅ Code quality checks")
    st.write("✅ AI-powered code review")

# Sample Python code
sample_code = '''def calculate_total(price, quantity):
    try:
        return price * quantity
    except:
        return 0

user_input = "2 + 3"
result = eval(user_input)
print(result)
'''

# Code input
code = st.text_area(
    "Paste your Python code here:",
    value=sample_code,
    height=300
)

# IMPORTANT: Define both buttons before using them
col1, col2 = st.columns(2)

with col1:
    static_clicked = st.button(
        "🔍 Static Code Analysis",
        type="primary",
        use_container_width=True
    )

with col2:
    ai_clicked = st.button(
        "✨ AI Code Review",
        use_container_width=True
    )

# Static code analysis
if static_clicked:
    if not code.strip():
        st.warning("Please enter Python code first.")
    else:
        result = analyze_code(code)

        st.divider()
        st.header("📋 Static Code Review Report")

        if result["valid"]:
            st.success("No syntax errors detected.")
        else:
            st.error("Syntax error detected.")

        st.write(result["summary"])

        for issue in result["issues"]:
            message = (
                f"Line {issue['line']}: {issue['message']}"
            )

            if issue["severity"] == "Error":
                st.error(message)
            elif issue["severity"] == "Warning":
                st.warning(message)
            else:
                st.info(message)

# AI-powered code review
if ai_clicked:
    if not code.strip():
        st.warning("Please enter Python code first.")

    elif not api_key.strip():
        st.warning("Please enter your Gemini API key in the sidebar.")

    else:
        st.divider()
        st.header("🧠 Gemini AI Code Review")

        try:
            with st.spinner("DevMate AI is reviewing your code..."):
                review = get_ai_review(code, api_key)

            st.markdown(review)

            st.download_button(
                label="⬇️ Download AI Review",
                data=review,
                file_name="devmate_ai_review.md",
                mime="text/markdown"
            )

        except Exception as error:
            st.error("AI review failed. Here are the error details:")
            st.code(f"{type(error).__name__}: {error}")

# Footer
st.divider()
st.caption(
    "DevMate AI is an educational prototype. "
    "Always verify AI-generated suggestions."
)
