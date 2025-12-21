# data = {
#     "email": extract_email(text),
#     "phone": extract_phone(text),
#     "links": extract_links(text),
#     "skills": extract_skills(text),
#     "education": extract_section(text, ["education", "academic"]),
#     "experience": extract_section(text, ["experience", "employment"]),
#     "projects": extract_section(text, ["projects"]),
#     "conferences": extract_section(text, ["conferences", "conferences attended"]),
#     "certifications": extract_section(text, ["certifications"])
# }
from parser.sections import extract_section

data = {
    "email": extract_email(text),
    "phone": extract_phone(text),
    "links": extract_links(text),
    "skills": extract_skills(text),
    "education": extract_section(text, "education"),
    "experience": extract_section(text, "experience"),
    "projects": extract_section(text, "projects"),
    "conferences": extract_section(text, "conferences"),
    "certifications": extract_section(text, "certifications")
}


def is_section_header(line):
    clean = line.strip().lower()
    return clean in ALL_SECTION_HEADERS

def extract_section(text, section_keywords):
    lines = text.split("\n")
    capture = False
    result = []

    for line in lines:
        clean_line = line.strip().lower()

        # Start capturing when section header found
        if not capture and any(k in clean_line for k in section_keywords) and is_section_header(clean_line):
            capture = True
            continue

        # Stop capturing ONLY when a NEW section header appears
        if capture and is_section_header(clean_line):
            break

        # Collect content
        if capture and clean_line:
            result.append(clean_line)

    return result if result else "Not provided"
