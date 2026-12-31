import chromadb


client = chromadb.PersistentClient(path="chroma_db")

collection = client.get_or_create_collection(
    name="study_materials"
)


def store_chunks(chunks, embeddings):
    for index, chunk in enumerate(chunks):
        collection.upsert(
            ids=[str(index)],
            documents=[chunk["text"]],
            embeddings=[embeddings[index].tolist()],
            metadatas=[{"page": chunk["page"]}]
        )


def search_chunks(query_embedding, top_k=3):
    results = collection.query(
        query_embeddings=[query_embedding.tolist()],
        n_results=top_k
    )

    return results