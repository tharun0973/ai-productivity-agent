from langchain_community.llms import Ollama

def create_notetaker_agent():
    llm = Ollama(model="tinyllama")

    def take_notes(prompt: str) -> str:
        full_prompt = f"""
Take notes on the following meeting. Rephrase clearly. Return a short list of agenda, discussion points, decisions, and follow-ups. Do not invent details or ask questions. Just summarize the input.

Content:
{prompt}
"""
        return llm.invoke(full_prompt)

    return take_notes
