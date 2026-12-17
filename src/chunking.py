
import re


# 1. Fixed-size chunking
def fixed_chunks(text, size=500, overlap=50):

    if size <= 0 or overlap < 0 or overlap >= size:
        raise ValueError("Invalid chunk size or overlap")

    chunks = []
    start = 0

    while start < len(text):

        end = start + size

        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        if end >= len(text):
            break

        start = end - overlap

    return chunks


# 2. Recursive chunking
def recursive_chunks(text, size=500, overlap=50):

    if size <= 0 or overlap < 0 or overlap >= size:
        raise ValueError("Invalid chunk size or overlap")

    separators = ["\n\n", "\n", ". ", " "]

    def split_text(text, separators):

        if len(text) <= size:
            return [text] if text.strip() else []

        if not separators:
            return fixed_chunks(text, size, 0)

        separator = None

        for sep in separators:
            if sep in text:
                separator = sep
                break

        if separator is None:
            return fixed_chunks(text, size, 0)

        parts = text.split(separator)

        chunks = []
        current = ""

        for part in parts:

            if len(part) > size:

                if current:
                    chunks.append(current.strip())
                    current = ""

                chunks.extend(
                    split_text(part, separators[1:])
                )

            else:

                candidate = current + separator + part if current else part

                if len(candidate) <= size:
                    current = candidate

                else:
                    if current:
                        chunks.append(current.strip())

                    current = part

        if current:
            chunks.append(current.strip())

        return chunks

    base_chunks = split_text(text, separators)

    # Add overlap between chunks
    result = []

    for i, chunk in enumerate(base_chunks):

        if i > 0:
            chunk = base_chunks[i - 1][-overlap:] + chunk

        result.append(chunk)

    return result


# 3. Token-based chunking
def token_chunks(text, size=100, overlap=10):

    if size <= 0 or overlap < 0 or overlap >= size:
        raise ValueError("Invalid token size or overlap")

    tokens = re.findall(r"\w+|[^\w\s]", text)

    chunks = []

    step = size - overlap

    for i in range(0, len(tokens), step):

        chunk = " ".join(tokens[i:i + size])

        if chunk:
            chunks.append(chunk)

    return chunks


# 4. Markdown-based chunking
def markdown_chunks(text, size=500, overlap=50):

    sections = re.split(
        r"(?=^#{1,6}\s+)",
        text,
        flags=re.MULTILINE
    )

    chunks = []

    for section in sections:

        section = section.strip()

        if not section:
            continue

        if len(section) <= size:
            chunks.append(section)

        else:
            chunks.extend(
                recursive_chunks(section, size, overlap)
            )

    return chunks


# Available chunking strategies
STRATEGIES = {
    "fixed": fixed_chunks,
    "recursive": recursive_chunks,
    "token": token_chunks,
    "markdown": markdown_chunks
}
