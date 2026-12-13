
from pdf_reader import extract_text_from_pdf


def create_chunks(text, chunk_size=500, overlap=50):

    if chunk_size <= 0 or overlap < 0 or overlap >= chunk_size:
        raise ValueError("Invalid chunk size or overlap")

    chunks = []

    start = 0

    while start < len(text):

        end = start + chunk_size

        chunk = text[start:end]

        chunks.append(chunk)

        start += chunk_size - overlap

    return chunks


# Read our PDF
pdf_text = extract_text_from_pdf("../documents/sample.pdf")

# Divide the extracted text
chunks = create_chunks(pdf_text, chunk_size=500, overlap=50)

print("Total chunks:", len(chunks))

# Display each chunk
for index, chunk in enumerate(chunks):

    print(f"\n--- Chunk {index + 1} ---")
    print(chunk)
