from data_ingestion.loader import load_pdf
from chunking.chunker import chunk_text
from embeddings.embedder import embed_texts
from vector_store.faiss_store import FaissStore

# 1. 載入文件
docs = load_pdf("data/sample.pdf")

# 2. Chunk
all_chunks = []
for d in docs:
    all_chunks.extend(chunk_text(d))

texts = [c["content"] for c in all_chunks]

# 3. Embedding
embeddings = embed_texts(texts)

# 4. 建立向量庫
store = FaissStore(dim=len(embeddings[0]))
store.add(embeddings, all_chunks)

# 5. 查詢
query = "什麼是自然科學領域的課程目標？"
query_embedding = embed_texts([query])[0]
results = store.search(query_embedding, k=1)

print("【檢索結果】")
for r in results:
    print(r["content"])
    print("來源：", r["metadata"])

# === 組 RAG Prompt（展示用） ===

with open("prompts/system.txt", encoding="utf-8") as f:
    system_prompt = f.read()

retrieved_context = "\n\n".join(
    [f"(來源:{r['metadata']['source']} p.{r['metadata']['page']})\n{r['content']}"
     for r in results]
)

final_prompt = system_prompt.format(
    retrieved_context=retrieved_context,
    question=query
)

print("\n【RAG Prompt（送給 GPT 的內容）】\n")
print(final_prompt)