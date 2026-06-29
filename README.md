# AI Resume Optimizer

An AI-powered web app that analyzes your resume's ATS compatibility and gives specific improvement suggestions.

## What it does

- Upload your resume as a PDF
- AI scores it across 5 categories out of 100
- Shows exactly which areas to improve with specific suggestions
- Built with a futuristic dark UI

## Score categories

| Category | Points |
|---|---|
| Structure & contact info | /15 |
| Quantified achievements | /25 |
| Keyword relevance | /25 |
| Formatting & ATS-readability | /20 |
| Action verbs & clarity | /15 |

## Tech stack

- **Backend:** Python, Flask
- **AI:** Google Gemini API
- **PDF parsing:** pdfplumber
- **Frontend:** HTML, CSS, JavaScript
- **Deployment:** Render.com

## Run locally

```bash
git clone https://github.com/Anwar-kamal7451/resume-optimizer
cd resume-optimizer
python -m venv venv
venv\Scripts\activate
pip install flask pdfplumber google-genai python-dotenv
```

Create a `.env` file:
