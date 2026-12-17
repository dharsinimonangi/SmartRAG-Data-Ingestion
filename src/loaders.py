
from pathlib import Path
from pypdf import PdfReader


# Supported document formats
SUPPORTED_FORMATS = [".txt", ".md", ".pdf"]


# Read a single document
def load_file(file_path):

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    extension = path.suffix.lower()

    if extension == ".txt" or extension == ".md":

        text = path.read_text(encoding="utf-8")

    elif extension == ".pdf":

        reader = PdfReader(str(path))

        text = ""

        for page in reader.pages:
            text += page.extract_text() or ""
            text += "\n"

    else:
        raise ValueError("Unsupported file format")

    return text


# Read multiple documents from a folder
def load_documents(folder_path):

    folder = Path(folder_path)

    documents = []

    for file_path in folder.rglob("*"):

        if file_path.is_file() and file_path.suffix.lower() in SUPPORTED_FORMATS:

            try:
                text = load_file(file_path)

                if text.strip():

                    document = {
                        "source": file_path.name,
                        "file_type": file_path.suffix.lower(),
                        "text": text
                    }

                    documents.append(document)

                    print("Loaded:", file_path.name)

            except Exception as error:
                print("Error reading", file_path.name, error)

    return documents
