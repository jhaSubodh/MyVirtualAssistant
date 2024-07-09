"""

memory = {}


def remember(query):
    # Check if the query starts with "remember about"
    if query.lower().startswith("remember about"):
        # Extract the memory topic from the query
        memory_topic = query[14:].strip()
        return {"topic": memory_topic, "content": None}
    else:
        # Check if the query starts with "remember that"
        if query.lower().startswith("remember that"):
            # Extract the memory content from the query
            memory_content = query[14:].strip()
            return {"topic": None, "content": memory_content}
        else:
            return None

def recall(memory, topic):
    if memory and topic in memory:
        return memory[topic]
    else:
        return "I don't remember anything about that."

"""
