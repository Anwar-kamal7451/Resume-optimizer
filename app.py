from flask import Flask, render_template, request
import pdfplumber
from google import genai
import os
import json
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/analyze", methods=['POST'])
def analyze():
    if 'resume' not in request.files or request.files['resume'].filename == '':
        return "<h2>No file was uploaded. Please go back and select a resume.</h2><a href='/'>← Try again</a>", 400

    uploaded_file = request.files['resume']
    resume_text = ""

    
    with pdfplumber.open(uploaded_file) as pdf:
        for page in pdf.pages:
            resume_text += page.extract_text()
    prompt = f"""You are an expert ATS (Applicant Tracking System) resume analyzer. Score this resume out of 100 using this EXACT rubric:

- Contact info & structure (15 points): Has clear name, email, phone, standard section headers (Experience, Education, Skills)
- Quantified achievements (25 points): Uses numbers, percentages, metrics to show impact (e.g. "increased sales by 30%")
- Keyword relevance (25 points): Uses industry-standard skill/tool names that match common job descriptions in this field
- Formatting & ATS-readability (20 points): No tables/columns/graphics that confuse ATS parsers, consistent fonts, standard date formats
- Action verbs & clarity (15 points): Starts bullet points with strong action verbs, avoids vague language

Calibration guide: A typical working professional's resume usually scores 55-80. Only score below 40 if there are severe, obvious problems. Only score above 90 if the resume is genuinely excellent across all 5 categories.

Respond with ONLY valid JSON, no other text, no markdown backticks. Use this exact structure:
{{
    "ats_score": <total out of 100>,
    "category_scores": {{
        "structure": <out of 15>,
        "quantified_achievements": <out of 25>,
        "keyword_relevance": <out of 25>,
        "formatting": <out of 20>,
        "action_verbs": <out of 15>
    }},
    "summary": "<one sentence overall assessment>",
    "improvements": [
        "<specific improvement 1>",
        "<specific improvement 2>",
        "<specific improvement 3>"
    ]
}}

Resume:
{resume_text}"""

    try:
        response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
        config={
            "temperature": 0
        }
    )

        raw_text = response.text.strip()
        raw_text = raw_text.replace("```json", "").replace("```", "").strip()

        print(raw_text)

        result = json.loads(raw_text)
        return render_template("result.html", result=result)

    except Exception as e:
        print(f"Error occurred: {e}")
        return "<h2>Our AI service is temporarily busy. Please wait a moment and try again.</h2><a href='/'>← Try again</a>", 503

if __name__ == "__main__":
    app.run(debug=True)