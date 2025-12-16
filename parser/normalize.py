def normalize(text):
    text = text.lower()
    text = text.replace("•", " ")
    text = " ".join(text.split())
    return text
