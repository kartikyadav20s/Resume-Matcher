# Resume vs Job Description Matcher

A web app built with **Django** and **NLP** that compares a resume (PDF) with a job description. It shows a match score, the skills you already have, and the skills you're missing.

## Features
- Upload a resume as a PDF and paste any job description
- Overall match score (text similarity + skill match)
- Matched skills (green) and missing skills (red)
- Suggestions for improving the resume
- The resume is processed in memory and never stored

## Tech stack
- **Backend:** Python, Django
- **NLP:** spaCy (cleaning, lemmatization), scikit-learn (TF-IDF, cosine similarity)
- **PDF reading:** pdfplumber
- **Frontend:** HTML, CSS

## How it works
1. Extract text from the uploaded PDF
2. Clean the text: lowercase, remove stop words, lemmatize
3. Convert both texts to TF-IDF vectors and compute cosine similarity (text similarity)
4. Find known skills in both texts to get matched and missing skills (skill match)
5. Final score = 50% text similarity + 50% skill match

## How to run locally
```bash
git clone https://github.com/rudrakshrathod77-max/resume-matcher.git
cd resume-matcher
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
python -m spacy download en_core_web_sm
python manage.py migrate
python manage.py runserver
```
Then open http://127.0.0.1:8000/ in your browser.

## Project structure
```
resume_matcher/
├── config/          # Django project settings and main URLs
├── matcher/
│   ├── nlp.py       # NLP logic: PDF reading, cleaning, scoring
│   ├── forms.py     # Upload form and validation
│   ├── views.py     # Connects form, NLP and page
│   ├── urls.py      # App URLs
│   ├── templates/   # HTML page
│   └── static/      # CSS
├── manage.py
└── requirements.txt
```

## Limitations
- Skill matching uses a fixed skills list, so skills outside the list are not detected
- Matching is based on words, not meaning (for example, "ML" is not matched with "machine learning")
- Scanned (image-only) PDFs cannot be read

## Future improvements
- Semantic matching with sentence embeddings
- Save analysis history and user login
- Charts for matched and missing skills
- Section-wise resume analysis

## Author
Your Name, College Name