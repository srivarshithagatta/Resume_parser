def normalize(text):
    lines = text.split('\n')
    normalized_lines = []
    for line in lines:
        line = line.lower()
        line = line.replace("•", " ")
        line = " ".join(line.split())
        normalized_lines.append(line)
    return '\n'.join(normalized_lines)
