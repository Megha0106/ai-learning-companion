from app.tools.rag_tool import search_knowledge_base
from app.tools.planner_tool import generate_study_plan
from app.tools.progress_tool import (
    mark_topic_complete,
    mark_topic_pending,
    view_progress
)


def run_agent(query: str):
    query_lower = query.lower()

    # 📚 Knowledge queries (RAG)
    if "what" in query_lower or "explain" in query_lower:
        return search_knowledge_base(query)

    # 📅 Study planning
    elif "plan" in query_lower:
        return generate_study_plan(query)

    # ✅ Mark complete
    elif "complete" in query_lower:
        topic = query_lower.replace("complete", "").strip()
        return mark_topic_complete(topic)

    # ⏳ Mark pending
    elif "pending" in query_lower:
        topic = query.replace("pending", "").strip()
        return mark_topic_pending(topic)

    # 📊 Show progress
    elif "progress" in query_lower:
        return view_progress()

    return "I'm still learning to handle that request."