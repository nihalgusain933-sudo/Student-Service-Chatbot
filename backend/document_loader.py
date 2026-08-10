from pathlib import Path

file_path = Path(__file__).parent.parent / "data" / "documents" / "student_services.txt"

def load_document():
    with open(file_path, "r", encoding="utf-8") as file:
        text = file.read()

    return text