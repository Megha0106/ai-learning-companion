from app.llm_provider import generate_response
from app.memory.store import get_progress
from app.rag.retriever import get_retriever


def generate_study_plan(topic: str, days: int = 5):

    progress = get_progress()

    retriever = get_retriever()
    docs = retriever.invoke(topic)

    context = "\n".join([doc.page_content for doc in docs])

    prompt = f"""
    Create a {days}-day study plan.

    Topic: {topic}

    User progress:
    {progress}

    Study material:
    {context}

    Make it personalized and practical.
    """

    return generate_response(prompt)