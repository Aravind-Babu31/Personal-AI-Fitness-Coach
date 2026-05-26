from crewai import Agent, Crew, Task, Process, LLM

# === CrewAI's own LLM wrapper (works with your gemma2:2b) ===
llm = LLM(
    model="ollama/gemma2:2b",
    base_url="http://localhost:11434",
    temperature=0.7,
)

print("✅ Using CrewAI LLM wrapper with gemma2:2b\n")

# ==================== AGENTS ====================

fitness_coach = Agent(
    role="Personal Fitness Coach",
    goal="Create safe and effective workout plans based on user's goal, level, and equipment.",
    backstory="You are a certified personal trainer with 10 years of experience.",
    llm=llm,
    verbose=True,
    allow_delegation=False
)

nutritionist = Agent(
    role="Professional Nutritionist",
    goal="Provide healthy meal suggestions and macro analysis for fitness goals.",
    backstory="You are a registered nutritionist specializing in Indian diets and weight management.",
    llm=llm,
    verbose=True,
    allow_delegation=False
)

motivator = Agent(
    role="Motivational Coach",
    goal="Keep the user motivated and accountable.",
    backstory="You are an energetic and supportive fitness motivator.",
    llm=llm,
    verbose=True,
    allow_delegation=False
)

# ==================== TASKS ====================

task1 = Task(
    description="Create a simple 7-day beginner home workout plan for weight loss (no equipment needed).",
    expected_output="Clear weekly schedule with exercise name, sets, reps, and rest days.",
    agent=fitness_coach
)

task2 = Task(
    description="Suggest a full day Indian vegetarian meal plan for weight loss with approx calories.",
    expected_output="Breakfast, Mid-meal, Lunch, Evening snack, Dinner with calorie estimates.",
    agent=nutritionist
)

task3 = Task(
    description="Give a short, powerful motivational message for a beginner who just started their fitness journey.",
    expected_output="One encouraging motivational paragraph.",
    agent=motivator
)

# ==================== CREW ====================

crew = Crew(
    agents=[fitness_coach, nutritionist, motivator],
    tasks=[task1, task2, task3],
    process=Process.sequential,
    verbose=True,          # ← Changed to True (boolean)
    memory=False
)

print("🚀 Starting Your Personal AI Fitness Coach Crew...\n")
result = crew.kickoff()

print("\n" + "="*70)
print("FINAL RESULT FROM YOUR FITNESS COACH TEAM:")
print(result)