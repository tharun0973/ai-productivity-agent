from langchain.memory import ConversationBufferMemory

def get_shared_memory():
    return ConversationBufferMemory(
        memory_key="chat_history",
        return_messages=True
    )
