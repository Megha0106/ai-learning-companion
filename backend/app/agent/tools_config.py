from app.tools.rag_tool import search_knowledge_base
from app.tools.planner_tool import generate_study_plan
from app.tools.progress_tool import (
    mark_topic_complete,
    mark_topic_pending,
    view_progress
)

TOOLS = [
    {
        "name": "search",
        "description": "Answer knowledge questions",
        "function": search_knowledge_base
    },
    {
        "name": "planner",
        "description": "Create study plans",
        "function": generate_study_plan
    },
    {
        "name": "complete",
        "description": "Mark topic as completed",
        "function": mark_topic_complete
    },
    {
        "name": "pending",
        "description": "Mark topic as pending",
        "function": mark_topic_pending
    },
    {
        "name": "progress",
        "description": "View learning progress",
        "function": view_progress
    }
]