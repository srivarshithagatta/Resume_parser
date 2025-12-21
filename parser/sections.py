# ALL_SECTION_HEADERS = [
#     "education",
#     "academic",
#     "experience",
#     "employment",
#     "projects",
#     "certifications",
#     "skills",
#     "technical skills",
#     "conferences",
#     "conferences attended",
#     "workshops",
#     "publications",
#     "achievements",
#     "awards",
#     "languages",
#     "interests",
#     "references"
# ]

# def is_section_header(line):
#     clean = line.strip().lower()
#     return clean in ALL_SECTION_HEADERS

# def extract_section(text, section_keywords):
#     lines = text.split("\n")
#     capture = False
#     result = []

#     for line in lines:
#         clean_line = line.strip().lower()

#         # START: detect correct section header
#         if not capture and any(k == clean_line for k in section_keywords):
#             capture = True
#             continue

#         # STOP: when another section header appears
#         if capture and is_section_header(clean_line):
#             break

#         # Collect content
#         if capture and clean_line:
#             result.append(clean_line)

#     return result if result else "Not provided"

# # Add this new function
# from .extract_text import extract_text
# from .normalize import normalize
# from .basic_fields import extract_email, extract_phone, extract_links

# def parse_resume(file_path):
#     # Extract raw text from the file
#     raw_text = extract_text(file_path)

#     # Normalize the text
#     normalized_text = normalize(raw_text)

#     # Extract basic fields
#     email = extract_email(normalized_text)
#     phone = extract_phone(normalized_text)
#     links = extract_links(normalized_text)

#     # Extract sections
#     sections = {}
#     for header in ALL_SECTION_HEADERS:
#         sections[header] = extract_section(normalized_text, [header])

#     # Return structured data
#     return {
#         "email": email,
#         "phone": phone,
#         "links": links,
#         **sections
#     }
from .extract_text import extract_text
from .normalize import normalize
from .basic_fields import extract_email, extract_phone, extract_links

SECTION_GROUPS = {
    "projects": [
        "projects",
        "key projects",
        "project experience",
        "academic projects",
        "major projects",
        "personal projects"
    ],
    "experience": [
        "experience",
        "work experience",
        "professional experience",
        "employment"
    ],
    "education": [
        "education",
        "academic",
        "academics"
    ],
    "certifications": [
        "certifications",
        "certificates",
        "licenses"
    ],
    "conferences": [
        "conferences",
        "conferences attended",
        "workshops"
    ],
    "skills": [
        "skills",
        "technical skills",
        "core skills"
    ]
}

ALL_HEADERS = [h for group in SECTION_GROUPS.values() for h in group]

def normalize_header(line):
    return line.strip().lower()

def is_header(line):
    return normalize_header(line) in ALL_HEADERS

def extract_section(text, target_section):
    """
    target_section = 'projects', 'education', etc.
    """
    keywords = SECTION_GROUPS[target_section]
    lines = text.split("\n")
    capture = False
    result = []

    for line in lines:
        clean = normalize_header(line)

        # START when any matching heading found
        if not capture and clean in keywords:
            capture = True
            continue

        # STOP when another section header found
        if capture and is_header(clean) and clean not in keywords:
            break

        # COLLECT content
        if capture and clean:
            result.append(clean)

    return result if result else "Not provided"

def parse_resume(file_path):
    # Extract raw text from the file
    raw_text = extract_text(file_path)

    # Normalize the text
    normalized_text = normalize(raw_text)

    # Extract basic fields
    email = extract_email(normalized_text)
    phone = extract_phone(normalized_text)
    links = extract_links(normalized_text)

    # Extract sections
    sections = {}
    for section in SECTION_GROUPS.keys():
        sections[section] = extract_section(normalized_text, section)

    # Return structured data
    return {
        "email": email,
        "phone": phone,
        "links": links,
        **sections
    }
