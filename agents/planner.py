from langchain_community.llms import Ollama

def create_planner_agent():
    llm = Ollama(model="tinyllama")

    def generate_itinerary(prompt: str) -> str:
        full_prompt = f"""You are a travel planner. Based on the following request, generate a detailed itinerary:

Request: {prompt}

Format it with clear time blocks for morning, afternoon, and evening. Include meals, activities, and rest. End with a short tip or reflection."""
        return llm.invoke(full_prompt)

    return generate_itinerary
