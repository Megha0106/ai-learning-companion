from app.rag.retriever import get_retriever
from app.llm_provider import get_llm
from app.llm_provider import generate_response


def search_knowledge_base(query: str):
    retriever = get_retriever()
    docs = retriever.invoke(query)

    context = "\n".join([doc.page_content for doc in docs])

    llm = get_llm()

    response = generate_response(
    f"Answer the question based on context:\n{context}\n\nQuestion: {query}"
)

    return response