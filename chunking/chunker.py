def chunk_text(doc, chunk_size=300, overlap=50):
    words = doc["text"].split()
    chunks = []

    start = 0
    while start < len(words):
        end = start + chunk_size
        chunk_words = words[start:end]

        chunks.append({
            "content": " ".join(chunk_words),
            "metadata": {
                "source": doc["source"],
                "page": doc["page"]
            }
        })

        start = end - overlap

    return chunks


if __name__ == "__main__":
    from data_ingestion.loader import load_pdf

    docs = load_pdf("data/sample.pdf")
    chunks = chunk_text(docs[0])

    print("Chunk 數量：", len(chunks))
    print("第一個 chunk：")
    print(chunks[0]["content"][:300])
    print("Metadata：", chunks[0]["metadata"])
