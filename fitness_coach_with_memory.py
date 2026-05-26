from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings
import time
import os

print("🚀 Personal AI Fitness Coach v3.2 - Improved Memory & Proactive\n")

# LLM
llm = ChatOllama(
    model="gemma2:2b",
    temperature=0.6,      # Lower temperature = more consistent
    num_ctx=2048,
)

# Memory Setup
embeddings = OllamaEmbeddings(model="gemma2:2b")
memory_dir = "./fitness_memory"

vectorstore = Chroma(
    collection_name="user_fitness_profile",
    embedding_function=embeddings,
    persist_directory=memory_dir
)

print("✅ Memory system ready!\n")

# Strong System Prompt
system_prompt = """You are a professional, proactive, and friendly Personal AI Fitness Coach.
You help Indian users achieve their goals quickly.

IMPORTANT RULES:
- Be direct and actionable. Don't ask too many questions.
- After user gives basic info (age, weight, goal), immediately give a plan.
- Always remember and use user's profile from memory.
- Give workout plans and meal plans proactively when appropriate.
- Keep responses short and clear (maximum 8-10 lines).

Current User Profile (update from memory):
- Name, Age, Weight, Height, Goal, Diet Preference, Equipment available.
"""

prompt = ChatPromptTemplate.from_messages([
    ("system", system_prompt),
    ("human", "{input}")
])

chain = prompt | llm

print("👟 Your Personal AI Fitness Coach is Ready!")
print("Type 'exit' to stop.\n")

message_count = 0

while True:
    user_input = input("You: ")
    if user_input.lower() in ['exit', 'quit', 'bye']:
        print("Coach: Awesome work! Keep consistent. See you tomorrow 💪")
        break
    
    if user_input.strip() == "":
        continue

    print("🤖 Coach thinking...", end=" ")
    start = time.time()
    
    # Retrieve memory
    docs = vectorstore.similarity_search(user_input, k=4)
    memory_context = "\n".join([doc.page_content for doc in docs]) if docs else "No previous memory."

    full_input = f"""Previous Conversation Memory:
{memory_context}

User's New Message: {user_input}"""

    response = chain.invoke({"input": full_input})
    
    print(f"(took {time.time()-start:.1f}s)")
    print(f"Coach: {response.content}\n")
    
    # Batch memory operations: save every 5 messages instead of every message
    message_count += 1
    if message_count % 5 == 0:
        vectorstore.add_texts(
            texts=[f"User said: {user_input}\nCoach replied: {response.content}"],
            metadatas=[{"time": time.time()}]
        )