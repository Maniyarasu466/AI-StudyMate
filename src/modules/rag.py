from modules.embeddings import generate_embeddings
from modules.vector_store import search_chunks


def answer_question(question):
    query_embedding = generate_embeddings([
        {"text": question}
    ])[0]

    results = search_chunks(query_embedding)

    documents = results["documents"][0]
    metadatas = results["metadatas"][0]

    if not documents:
        return "Sorry, this is not in the uploaded notes."

    answer = "Relevant information from your notes:\n\n"

    for document, metadata in zip(documents, metadatas):
        answer += document + "\n"
        answer += f"Source: Page {metadata['page']}\n\n"

    return answer