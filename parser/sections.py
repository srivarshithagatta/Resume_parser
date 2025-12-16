def extract_section(text, keywords):
    lines = text.split("\n")
    capture = False
    result = []

    for line in lines:
        if any(k in line for k in keywords):
            capture = True
            continue
        if capture:
            if line.strip() == "":
                break
            result.append(line.strip())

    return result if result else "Not provided"
