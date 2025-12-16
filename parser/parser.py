from parser.extract_text import extract_text
from parser.normalize import normalize
from parser.basic_fields import extract_email, extract_phone, extract_links
from parser.sections import extract_section

SKILLS = [
    "python", "java", "sql", "html", "css",
    "javascript", "react", "flask", "django"
]

def extract_skills(text):
    found = [s for s in SKILLS if s in text]
    return found if found else "Not provided"

def parse_resume(file_path):
    raw_text = extract_text(file_path)
    text = normalize(raw_text)

    data = {
        "email": extract_email(text),
        "phone": extract_phone(text),
        "links": extract_links(text),
        "skills": extract_skills(text),
        "education": extract_section(text, ["education", "academic"]),
        "experience": extract_section(text, ["experience", "employment"]),
        "projects": extract_section(text, ["projects"]),
        "certifications": extract_section(text, ["certifications"])
    }

    return data
