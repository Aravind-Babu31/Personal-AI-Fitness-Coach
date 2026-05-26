from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
import time

print("🚀 Personal AI Fitness Coach v2 - Improved Version\n")

llm = ChatOllama(
    model="gemma2:2b",
    temperature=0.7,
    num_ctx=2048,   # Optimized for faster inference
)

system_prompt = """You are an expert Personal AI Fitness Coach, Nutritionist, and Motivator.
You specialize in helping Indian students and working professionals.

Key Rules:
- Always be encouraging but realistic.
- Give short, actionable advice.
- Ask only ONE question at a time to gather info.
- Remember user's age, weight, goal, diet preference, and equipment.
- Suggest home workouts, Indian vegetarian meals, and realistic plans.

Current User Profile (update as conversation goes):
- Age: Unknown
- Current Weight: Unknown
- Goal: Unknown
- Diet: Vegetarian preferred
"""

prompt = ChatPromptTemplate.from_messages([
    ("system", system_prompt),
    ("human", "{input}")
])

chain = prompt | llm

print("✅ Your Personal Fitness Coach is Ready!")
print("Type 'exit' to stop.\n")

conversation_history = []

while True:
    user_input = input("You: ")
    if user_input.lower() in ['exit', 'quit', 'bye']:
        print("Coach: Great work today! Keep going. See you tomorrow! 💪")
        break
    
    if user_input.strip() == "":
        continue

    print("🤖 Coach is thinking...", end=" ")
    start = time.time()
    
    response = chain.invoke({"input": user_input})
    
    print(f"(took {time.time()-start:.1f}s)")
    print(f"Coach: {response.content}\n")
    
    # Save conversation (basic memory)
    conversation_history.append({"user": user_input, "coach": response.content})