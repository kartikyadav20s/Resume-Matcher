import re
import spacy
import pdfplumber
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

nlp = spacy.load("en_core_web_sm")


def extract_text_from_pdf(file):
    text = ""
    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            text += (page.extract_text() or "") + "\n"
    return text


def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^a-z0-9+#.\s]", " ", text)
    doc = nlp(text)
    tokens = [t.lemma_ for t in doc if not t.is_stop and not t.is_space and len(t.text) > 1]
    return " ".join(tokens)


def match_score(resume_text, jd_text):
    resume_clean = clean_text(resume_text)
    jd_clean = clean_text(jd_text)

    vectorizer = TfidfVectorizer(ngram_range=(1, 2))
    vectors = vectorizer.fit_transform([resume_clean, jd_clean])
    score = cosine_similarity(vectors[0], vectors[1])[0][0]
    return round(score * 100, 2)


SKILLS = [
    # Programming
    "python", "java", "c++", "c#", "javascript", "typescript", "golang", "kotlin",
    "swift", "php", "ruby", "rust", "scala", "bash", "matlab",
    # Web
    "html", "css", "react", "angular", "vue", "node.js", "django", "flask",
    "fastapi", "spring boot", "rest api", "graphql", "bootstrap", "tailwind",
    # Data and databases
    "sql", "mysql", "postgresql", "mongodb", "redis", "sqlite", "firebase",
    "data analysis", "data visualization", "data structures", "algorithms",
    "pandas", "numpy", "matplotlib", "excel", "power bi", "tableau", "statistics",
    # AI/ML
    "machine learning", "deep learning", "nlp", "computer vision", "tensorflow",
    "pytorch", "scikit-learn", "keras", "opencv", "generative ai", "llm",
    "neural network", "data science",
    # Tools and cloud
    "git", "github", "docker", "kubernetes", "aws", "azure", "gcp", "linux",
    "ci/cd", "jenkins", "jira", "postman", "figma",
    # Core CS
    "object oriented programming", "system design", "operating system",
    "computer networks", "dbms", "multithreading", "unit testing",
    # Soft skills
    "communication", "teamwork", "problem solving", "leadership",
    "critical thinking", "time management", "project management",
    "product management", "analytical",
]


SKILL_ALIASES = {
    "machine learning": ["machine learning", "ml"],
    "deep learning": ["deep learning", "dl"],
    "nlp": ["nlp", "natural language processing"],
    "javascript": ["javascript", "js"],
    "node.js": ["node.js", "nodejs", "node js"],
    "postgresql": ["postgresql", "postgres"],
    "data structures": ["data structures", "dsa"],
    "object oriented programming": ["object oriented programming", "object-oriented programming", "oop", "oops"],
    "rest api": ["rest api", "rest apis", "restful api", "restful apis"],
    "scikit-learn": ["scikit-learn", "sklearn", "scikit learn"],
    "ci/cd": ["ci/cd", "cicd", "ci cd"],
    "generative ai": ["generative ai", "genai", "gen ai"],
    "llm": ["llm", "llms", "large language model", "large language models"],
    "aws": ["aws", "amazon web services"],
    "gcp": ["gcp", "google cloud"],
    "power bi": ["power bi", "powerbi"],
    "computer vision": ["computer vision", "cv"],
}


def find_skills(text):
    text = text.lower()
    found = set()
    for skill in SKILLS:
        variants = SKILL_ALIASES.get(skill, [skill])
        for v in variants:
            pattern = r"(?<![\w+#])" + re.escape(v) + r"(?![\w+#])"
            if re.search(pattern, text):
                found.add(skill)
                break
    return found


def analyse(resume_text, jd_text):
    resume_skills = find_skills(resume_text)
    jd_skills = find_skills(jd_text)
    matched = sorted(resume_skills & jd_skills)
    missing = sorted(jd_skills - resume_skills)

    skill_pct = round(len(matched) / len(jd_skills) * 100, 2) if jd_skills else 0
    overall = match_score(resume_text, jd_text)
    final = round(0.7 * skill_pct + 0.3 * overall, 2)
    return {
        "final_score": final,
        "text_similarity": overall,
        "skill_score": skill_pct,
        "matched": matched,
        "missing": missing,
    }