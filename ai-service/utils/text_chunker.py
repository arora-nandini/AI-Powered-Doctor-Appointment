import re
# re stands for regular expressions
def clean_text(text):
    # Remove extra spaces and newlines
    text = re.sub(r'\s+', ' ', text)
    return text.strip()

# This function splits text into smaller pieces.
def chunk_text(text, chunk_size=100, overlap=20):
    """
    Splits text into chunks with overlap
    chunk_size = number of words per chunk
    overlap = words shared between chunks
    """

    text = clean_text(text)
    words = text.split()

    chunks = []
    start = 0

    while start < len(words):
        end = start + chunk_size
        chunk = words[start:end]
        chunks.append(" ".join(chunk))

        start += (chunk_size - overlap)

    return chunks