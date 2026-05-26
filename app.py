import streamlit as st
from langchain_ollama import ChatOllama
from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings
from PIL import Image
import time
import json
import os
from datetime import datetime

st.set_page_config(page_title="Personal AI Fitness Coach", page_icon="", layout="wide")

st.title(" Personal AI Fitness Coach")
st.caption("Your Autonomous Health & Fitness Companion ")

# ====================== LOAD MODELS ======================
@st.cache_resource
def load_llm():
    return ChatOllama(model="gemma2:2b", temperature=0.6, num_ctx=2048)

llm = load_llm()

@st.cache_resource
def load_memory():
    embeddings = OllamaEmbeddings(model="gemma2:2b")
    return Chroma(
        collection_name="user_fitness_profile",
        embedding_function=embeddings,
        persist_directory="./fitness_memory"
    )

vectorstore = load_memory()

# ====================== PERSISTENT PROFILE STORAGE ======================
PROFILE_FILE = "user_profile.json"
PROGRESS_FILE = "progress_history.json"

def load_profile_from_file():
    """Load profile from JSON file"""
    if os.path.exists(PROFILE_FILE):
        try:
            with open(PROFILE_FILE, "r") as f:
                return json.load(f)
        except:
            return None
    return None

def save_profile_to_file(profile):
    """Save profile to JSON file"""
    with open(PROFILE_FILE, "w") as f:
        json.dump(profile, f, indent=4)

def save_progress_record(weight=None, goal=None):
    """Save weight/progress history with timestamp"""
    progress_data = []
    if os.path.exists(PROGRESS_FILE):
        try:
            with open(PROGRESS_FILE, "r") as f:
                progress_data = json.load(f)
        except:
            progress_data = []
    
    record = {"timestamp": datetime.now().isoformat()}
    if weight is not None:
        record["weight"] = weight
    if goal is not None:
        record["goal"] = goal
    
    progress_data.append(record)
    with open(PROGRESS_FILE, "w") as f:
        json.dump(progress_data, f, indent=4)

# ====================== DYNAMIC PROFILE ======================
# Load from file or use defaults
loaded_profile = load_profile_from_file()

if "user_profile" not in st.session_state:
    if loaded_profile:
        st.session_state.user_profile = loaded_profile
    else:
        st.session_state.user_profile = {
            "name": "Aravind",
            "age": None,
            "weight": None,
            "height": None,
            "goal": None,
            "diet": "Non-Vegetarian",
            "equipment": "No gym equipment"
        }

# ====================== DETECT PROFILE UPDATE REQUEST ======================
def is_profile_update_request(text: str) -> bool:
    """Check if user is trying to update their profile"""
    keywords = ["update", "my profile", "i am", "i'm", "age", "weight", "height", "goal", "diet", "equipment"]
    text_lower = text.lower()
    # Must have 'update' or 'profile' AND at least 2 profile-related keywords
    has_update_intent = "update" in text_lower or "profile" in text_lower
    keyword_count = sum(1 for kw in keywords if kw in text_lower)
    return has_update_intent and keyword_count >= 2

# ====================== BETTER PROFILE UPDATER ======================
def update_profile_from_text(text: str):
    """Improved profile extractor"""
    import re
    text_lower = text.lower()

    # Name
    name_match = re.search(r"\b(?:my name is|i am|i'm|this is)\s+([A-Z][a-z]+(?:\s+[A-Z][a-z]+)?)\b", text)
    if name_match:
        st.session_state.user_profile["name"] = name_match.group(1).strip()

    # Age extraction with priority system (don't check is None)
    age_extracted = False
    
    # Priority 1: Look for explicit "years old" or "years" context
    age_match = re.search(r"(\d{1,2})\s*(?:years?\s*old|years?|yrs?|year old)", text_lower)
    if age_match and not age_extracted:
        captured_age = int(age_match.group(1))
        if 5 <= captured_age <= 100:
            st.session_state.user_profile["age"] = captured_age
            age_extracted = True
    
    # Priority 2: Look for "age is X" or "age: X" patterns
    if not age_extracted:
        age_match2 = re.search(r"(?:age\s*(?:is|:))\s*(\d{1,2})\b", text_lower)
        if age_match2:
            captured_age = int(age_match2.group(1))
            if 5 <= captured_age <= 100:
                st.session_state.user_profile["age"] = captured_age
                age_extracted = True
    
    # Priority 3: Look for "i am X years" pattern (to avoid height confusion)
    if not age_extracted:
        age_match3 = re.search(r"(?:i\s*(?:am|'m))\s*(\d{1,2})\s+(?:years?|yrs?)", text_lower)
        if age_match3:
            captured_age = int(age_match3.group(1))
            if 5 <= captured_age <= 100:
                st.session_state.user_profile["age"] = captured_age

    # Weight - Check for relative changes FIRST (gained/lost X kg)
    weight_change_match = re.search(r"(?:gained|lost|gain|loss|increase|decrease|went up|went down|reduced|up)\s+(\d{1,2}(?:\.\d+)?)\s*(kg|kgs|kilogram|kilograms|kilo|lb|lbs|pound|pounds)", text_lower)
    if weight_change_match and st.session_state.user_profile.get("weight"):
        change_amount = float(weight_change_match.group(1))
        change_unit = weight_change_match.group(2).lower()
        
        # Check if it's a gain or loss
        is_gain = any(word in text_lower for word in ["gained", "gain", "increase", "went up", "up"])
        is_loss = any(word in text_lower for word in ["lost", "loss", "decrease", "went down", "reduced"])
        
        # Convert to kg if needed
        if change_unit in ["lb", "lbs", "pound", "pounds"]:
            change_amount = change_amount * 0.453592
        
        current_weight = st.session_state.user_profile.get("weight", 0)
        if is_gain:
            st.session_state.user_profile["weight"] = int(round(current_weight + change_amount))
        elif is_loss:
            st.session_state.user_profile["weight"] = int(round(current_weight - change_amount))
    else:
        # Check for absolute weight values
        weight_match = re.search(r"(\d{2,3}(?:\.\d+)?)\s*(kg|kgs|kilogram|kilograms|kilo)", text_lower)
        if weight_match:
            st.session_state.user_profile["weight"] = int(float(weight_match.group(1)))
        else:
            lbs_match = re.search(r"(\d{2,3}(?:\.\d+)?)\s*(lb|lbs|pounds)", text_lower)
            if lbs_match:
                kilos = float(lbs_match.group(1)) * 0.453592
                st.session_state.user_profile["weight"] = int(round(kilos))

    # Height - Multiple patterns for flexibility
    height_match = re.search(r"(\d)\s*(?:ft|feet|')\s*(\d{1,2})?\s*(?:in|in\"|inch|inches)?", text_lower)
    if height_match:
        feet = height_match.group(1)
        inches = height_match.group(2) or "0"
        st.session_state.user_profile["height"] = f"{feet}'{inches}\""
    else:
        # Try pattern like "170cm" or "170 cm"
        cm_match = re.search(r"(\d{2,3}(?:\.\d+)?)\s*(?:c\.m|cm|centimeter|centimetres)", text_lower)
        if cm_match:
            st.session_state.user_profile["height"] = f"{cm_match.group(1)} cm"

    # Goal
    if any(word in text_lower for word in ["lose", "loss", "reduce", "cut"]):
        st.session_state.user_profile["goal"] = "Lose weight / fat"
    elif any(word in text_lower for word in ["gain", "build muscle", "muscle mass", "bulk"]):
        st.session_state.user_profile["goal"] = "Gain muscle / weight"
    elif any(word in text_lower for word in ["maintain", "keep fit", "stay fit"]):
        st.session_state.user_profile["goal"] = "Maintain fitness"

    # Diet - Check non-veg FIRST to avoid matching "vegetarian" in "non-vegetarian"
    if any(word in text_lower for word in ["non vegetarian", "non-veg", "non veg", "nonveg", "nonvegetarian", "non-vegetarian"]):
        st.session_state.user_profile["diet"] = "Non-Vegetarian"
    elif "vegan" in text_lower:
        st.session_state.user_profile["diet"] = "Vegan"
    elif "vegetarian" in text_lower:
        st.session_state.user_profile["diet"] = "Vegetarian"

    # Equipment
    if any(word in text_lower for word in ["no equipment", "no gym", "no gym equipment", "bodyweight only", "home only"]):
        st.session_state.user_profile["equipment"] = "No gym equipment"
    elif "dumbbell" in text_lower or "dumbbells" in text_lower:
        st.session_state.user_profile["equipment"] = "Dumbbells"
    elif "gym" in text_lower or "barbell" in text_lower or "treadmill" in text_lower:
        st.session_state.user_profile["equipment"] = "Gym access"

# ====================== MEAL ANALYSIS FUNCTION ======================
def analyze_meal_nutrition(meal_description: str):
    """Dedicated function for meal nutrition analysis"""
    with st.spinner("🤖 Analyzing meal nutrition..."):
        analysis_prompt = f"""You are a professional nutritionist analyzing a meal for detailed nutrition information only.

USER PROFILE:
- Fitness Goal: {st.session_state.user_profile['goal'] or 'General fitness'}
- Diet Type: {st.session_state.user_profile['diet']}
- Age: {st.session_state.user_profile['age'] or 'Unknown'} years
- Weight: {st.session_state.user_profile['weight'] or 'Unknown'} kg

MEAL DESCRIPTION: {meal_description}

PROVIDE DETAILED NUTRITION BREAKDOWN ONLY (No exercise advice):
1. **Estimated Total Calories**: [Give realistic range based on ingredients]
2. **Macronutrient Breakdown**:
   - Protein: X grams
   - Carbohydrates: X grams  
   - Fats: X grams
3. **Micronutrients Present**: List key vitamins and minerals (e.g., Iron, Calcium, Vitamin C, B vitamins)
4. **Nutrition Quality**: How balanced is this meal?
5. **Portion Size**: Is the portion appropriate for the weight/goal?
6. **Nutritional Strengths**: What makes this meal nutritious
7. **Nutritional Gaps**: What's missing (if any)
8. **Recommendations**: What could be added/removed to improve nutrition only

IMPORTANT: Focus ONLY on nutrition details with specific numbers. Do NOT suggest exercises, workouts, or training routines. Keep response to 10-12 sentences max."""
        
        response = llm.invoke(analysis_prompt)
        return response.content

# ====================== HELPER FUNCTION ======================
def generate_coach_response(user_message: str):
    # Check if this is a profile update request
    is_profile_update = is_profile_update_request(user_message)
    
    with st.spinner("🤖 Coach is thinking..."):
        
        # Try to update profile
        old_profile = st.session_state.user_profile.copy()
        update_profile_from_text(user_message)
        profile_changed = old_profile != st.session_state.user_profile
        
        # Save to file if profile changed
        if profile_changed:
            save_profile_to_file(st.session_state.user_profile)
            # Track weight changes
            if old_profile.get("weight") != st.session_state.user_profile.get("weight"):
                save_progress_record(weight=st.session_state.user_profile.get("weight"))
            # Track goal changes
            if old_profile.get("goal") != st.session_state.user_profile.get("goal"):
                save_progress_record(goal=st.session_state.user_profile.get("goal"))
        
        # For profile updates, just confirm changes without memory search
        if is_profile_update:
            profile_str = f"""Current User Profile:
- Name: {st.session_state.user_profile['name']}
- Age: {st.session_state.user_profile['age'] or 'Unknown'} years
- Weight: {st.session_state.user_profile['weight'] or 'Unknown'} kg
- Height: {st.session_state.user_profile['height'] or 'Unknown'}
- Goal: {st.session_state.user_profile['goal'] or 'Unknown'}
- Diet: {st.session_state.user_profile['diet']}
- Equipment: {st.session_state.user_profile['equipment']}"""

            system_prompt = "You are a fitness coach. User just updated their profile. Respond ONLY with a brief confirmation of their updated profile (2-3 sentences max). Do NOT give any fitness plans or advice yet. Just confirm what was updated."

            confirm_input = f"""{system_prompt}

{profile_str}

User message: {user_message}

Briefly confirm their profile update."""
            
            response = llm.invoke(confirm_input)
        else:
            # For regular questions, use full context with memory
            docs = vectorstore.similarity_search(user_message, k=3)
            memory_context = "\n".join([doc.page_content for doc in docs]) if docs else ""
            
            profile_str = f"""Current User Profile:
- Name: {st.session_state.user_profile['name']}
- Age: {st.session_state.user_profile['age'] or 'Unknown'} years
- Weight: {st.session_state.user_profile['weight'] or 'Unknown'} kg
- Height: {st.session_state.user_profile['height'] or 'Unknown'}
- Goal: {st.session_state.user_profile['goal'] or 'Unknown'}
- Diet: {st.session_state.user_profile['diet']}
- Equipment: {st.session_state.user_profile['equipment']}"""

            full_input = f"""You are a professional Fitness Coach. Be direct and helpful.
{profile_str}

Previous conversation:
{memory_context}

User question: {user_message}

IMPORTANT:
- Only answer fitness, nutrition, and motivation questions
- Keep response concise (5-8 sentences max)
- Reject off-topic questions politely
- Use user's profile to personalize advice"""

            response = llm.invoke(full_input)
        
        answer = response.content
        
        # Batch memory operations: save every 5 messages instead of every message
        st.session_state.message_count += 1
        if st.session_state.message_count % 5 == 0:
            vectorstore.add_texts(
                texts=[f"User: {user_message}\nCoach: {answer}"],
                metadatas=[{"time": time.time()}]
            )
        
        return answer

def render_sidebar():
    with st.sidebar:
        st.header("👤 Your Profile")
        st.write(f"**Name:** {st.session_state.user_profile['name']}")
        st.write(f"**Age:** {st.session_state.user_profile['age'] or 'Not updated'}")
        st.write(f"**Weight:** {st.session_state.user_profile['weight'] or 'Not updated'} kg")
        st.write(f"**Height:** {st.session_state.user_profile['height'] or 'Not updated'}")
        st.write(f"**Goal:** {st.session_state.user_profile['goal'] or 'Not updated'}")
        st.write(f"**Diet:** {st.session_state.user_profile['diet']}")
        st.write(f"**Equipment:** {st.session_state.user_profile['equipment']}")

        col1, col2 = st.columns(2)
        with col1:
            if st.button("Reset Profile"):
                st.session_state.user_profile = {
                    "name": "Aravind", "age": None, "weight": None, "height": None,
                    "goal": None, "diet": "Non-Vegetarian", "equipment": "No gym equipment"
                }
                # Delete saved profile file
                if os.path.exists(PROFILE_FILE):
                    os.remove(PROFILE_FILE)
                st.rerun()
        
        with col2:
            if st.button("📊 Progress"):
                st.session_state.show_progress = not st.session_state.get("show_progress", False)
        
        # Show progress history if button clicked
        if st.session_state.get("show_progress", False):
            st.divider()
            st.subheader("📈 Progress History")
            if os.path.exists(PROGRESS_FILE):
                try:
                    with open(PROGRESS_FILE, "r") as f:
                        progress_data = json.load(f)
                    
                    if progress_data:
                        # Show last 5 records
                        recent_progress = progress_data[-5:]
                        for record in reversed(recent_progress):
                            date_str = record.get("timestamp", "").split("T")[0]
                            if "weight" in record:
                                st.info(f"⚖️ Weight: {record['weight']} kg ({date_str})")
                            if "goal" in record:
                                st.success(f"🎯 Goal: {record['goal']} ({date_str})")
                    else:
                        st.write("No progress records yet.")
                except:
                    st.write("No progress records yet.")
            else:
                st.write("No progress records yet.")

# ====================== MEAL PHOTO ======================
st.subheader(" Meal Photo Analysis")
st.markdown("*Upload a meal photo and describe it - your coach will analyze nutrition details*")

col_upload, col_desc = st.columns([1, 1])

with col_upload:
    uploaded_file = st.file_uploader("Upload photo of your meal", type=["jpg", "jpeg", "png"], key="meal_upload")

with col_desc:
    st.write("**Describe your meal:**")

meal_description = st.text_area(
    "What foods are in this meal? (e.g., grilled chicken, brown rice, broccoli, olive oil)",
    placeholder="Describe the meal items, portions, and cooking method...",
    height=100,
    key="meal_desc"
)

if uploaded_file is not None and meal_description.strip():
    image = Image.open(uploaded_file)
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.image(image, caption="Your Meal", width=500)
    
    with col2:
        st.write(f"**Meal Description:** {meal_description}")
    
    if st.button("🔍 Analyze Meal Nutrition", type="primary", key="analyze_meal_btn"):
        with st.chat_message("user"):
            st.markdown(f"📸 **Meal Photo Analysis Request**\n\n**Description:** {meal_description}")
        
        with st.chat_message("assistant"):
            # Use dedicated meal analysis function
            answer = analyze_meal_nutrition(meal_description)
            st.markdown(answer)
            st.session_state.messages.append({
                "role": "assistant", 
                "content": f"Meal Analysis: {meal_description}\n\n{answer}"
            })
            
            # Save meal analysis to progress
            save_progress_record(goal=f"Meal analyzed: {meal_description[:30]}")
            st.success("✅ Meal analysis saved to your progress!")
elif uploaded_file is not None and not meal_description.strip():
    st.warning("⚠️ Please describe your meal to get a nutrition analysis")
elif meal_description.strip() and uploaded_file is None:
    st.info("💡 Upload a meal photo to proceed with analysis")

# ====================== CHAT ======================
if "messages" not in st.session_state:
    st.session_state.messages = []

if "message_count" not in st.session_state:
    st.session_state.message_count = 0

if "profile_updated" not in st.session_state:
    st.session_state.profile_updated = False

if "show_progress" not in st.session_state:
    st.session_state.show_progress = False

# Always render sidebar first so it updates properly
render_sidebar()

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ask your coach anything about fitness, diet, workout..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Store old profile to detect changes
    old_profile = st.session_state.user_profile.copy()

    with st.chat_message("assistant"):
        answer = generate_coach_response(prompt)
        st.markdown(answer)

    st.session_state.messages.append({"role": "assistant", "content": answer})
    
    # If profile was updated, rerun to refresh sidebar
    if old_profile != st.session_state.user_profile:
        st.session_state.profile_updated = True
        st.rerun()