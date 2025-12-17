from data_ingestion.loader import load_pdf
from chunking.chunker import chunk_text

docs = load_pdf("data/sample.pdf")
chunks = chunk_text(docs[0])

print("Chunk 數量：", len(chunks))
print("第一個 chunk：")
print(chunks[0]["content"][:300])
print("Metadata：", chunks[0]["metadata"])
