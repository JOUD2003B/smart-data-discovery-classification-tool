import pandas as pd
from docx import Document


def read_file(file_path, extension):

    if extension == ".txt":
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()

    elif extension == ".csv":
        df = pd.read_csv(file_path)
        return df.to_string()

    elif extension == ".xlsx":
        df = pd.read_excel(file_path)
        return df.to_string()

    elif extension == ".docx":
        doc = Document(file_path)
        text = []

        for paragraph in doc.paragraphs:
            text.append(paragraph.text)

        return "\n".join(text)

    return ""
