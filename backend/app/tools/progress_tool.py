from app.memory.store import update_progress, get_progress


def mark_topic_complete(topic: str):
    return update_progress(topic, "completed")


def mark_topic_pending(topic: str):
    return update_progress(topic, "pending")


def view_progress():
    data = get_progress()

    if not data:
        return "No progress yet. Start learning and mark topics!"

    result = "📊 Your Progress:\n"
    for topic, status in data.items():
        result += f"- {topic}: {status}\n"

    return result