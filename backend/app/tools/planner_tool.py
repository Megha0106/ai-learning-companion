from app.llm_provider import generate_response


def generate_study_plan(topic: str, days: int = 5):

    prompt = f"""
    Create a short {days}-day study plan for {topic}.
    Keep it simple and in bullet points.
    """

    return generate_response(prompt)