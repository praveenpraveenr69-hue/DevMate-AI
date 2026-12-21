
# DevMate AI – Intelligent Code Reviewer & Debugging Assistant

## Project Overview

DevMate AI is a Python-based code review application that helps developers identify common coding issues, understand potential bugs and improve code quality.

It combines Python AST-based static analysis with Google's Gemini AI to provide automated code feedback and suggestions.

## Features

- **Syntax Error Detection:** Identifies Python syntax errors.
- **Security Warnings:** Detects potentially unsafe eval() and exec() usage.
- **Code Quality Analysis:** Identifies bare except statements, long functions and long lines.
- **AI-Powered Code Review:** Uses Gemini to explain code, identify potential bugs and suggest improvements.
- **Automated Testing:** Uses Pytest to verify analyzer functionality.
- **Interactive Interface:** Provides a simple web interface using Streamlit.

## Technologies Used

- Python
- Streamlit
- Google Gemini API
- Python AST
- Pytest

## Project Structure

```text
DevMate_AI/
│
├── app.py
├── analyzer.py
├── ai_reviewer.py
├── README.md
├── requirements.txt
├── tests/
│   └── test_analyzer.py
└── .gitignore
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd DevMate_AI
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
streamlit run app.py
```

## How to Use

1. Open the DevMate AI web application.
2. Paste your Python source code into the editor.
3. Use Static Code Analysis to identify common coding issues.
4. Enter your Gemini API key in the sidebar to enable AI reviews.
5. Click AI Code Review to receive explanations and suggestions.

## Run Automated Tests

Execute:

```bash
python -m pytest -v
```

The analyzer currently has four automated tests covering clean code, syntax errors, bare except statements and eval() usage.

## Safety and Limitations

- Submitted source code is analyzed as text and is not executed by the application.
- AI reviews send submitted code to Google's Gemini API.
- API keys should never be committed to GitHub.
- Static checks cover selected coding patterns and are not a complete security audit.
- AI-generated suggestions should be reviewed and tested before use.

## Future Improvements

- Support additional programming languages.
- Add automated test case generation.
- Introduce downloadable code review reports.
- Add code complexity analysis.
- Improve detection of common software vulnerabilities.

## Author

Developed as an individual software development project.

**Project:** DevMate AI  
**Domain:** Software Development, Artificial Intelligence and Code Quality
