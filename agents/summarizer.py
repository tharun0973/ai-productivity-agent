from langchain_community.llms import Ollama

def create_summarizer_agent():
    llm = Ollama(model="tinyllama")

    def summarize_text(prompt: str) -> str:
        full_prompt = f"""
Summarize the following content clearly and concisely. Rephrase each point in your own words. Avoid repetition, filler, or invented details.

Content:
{prompt}
"""
        return llm.invoke(full_prompt)

    return summarize_text
