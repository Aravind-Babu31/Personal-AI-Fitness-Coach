from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage

print("✅ Testing with smaller model...")

llm = ChatOllama(
    model="gemma2:2b",      # Change this if you use another model
    temperature=0.7,
    num_ctx=2048,           # Reduced context to save memory
)

print("Sending message to coach...")
response = llm.invoke("Hello, you are my fitness coach. Say something motivational in one short sentence.")

print("\n🤖 Coach Response:")
print(response.content)