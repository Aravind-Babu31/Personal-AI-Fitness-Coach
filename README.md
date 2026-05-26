# 💪 Personal AI Fitness Coach

An **autonomous AI-powered fitness coaching system** that provides personalized workout plans, nutrition guidance, and progress tracking. Built with Streamlit, LangChain, and local LLM (Ollama).

![Version](https://img.shields.io/badge/version-1.0.0-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Python](https://img.shields.io/badge/python-3.8%2B-blue.svg)

---

## 🎯 Features

### ✨ **Smart Profile Management**
- 📋 Persistent profile storage (automatically saves across sessions)
- 🎨 Real-time profile updates from natural language input
- 📊 Intelligent data extraction using regex patterns
- 🔄 Progress tracking with timestamps

### 🤖 **Intelligent Coaching**
- Two-mode response system:
  - **Profile Mode**: Brief confirmations for profile updates
  - **Question Mode**: In-depth personalized advice with memory context
- Context-aware responses based on user history
- Fitness-focused Q&A with memory persistence

### 🍽️ **Meal Photo Analysis**
- Upload meal photos and describe contents
- Get detailed nutrition breakdown:
  - Estimated calories (range-based)
  - Macronutrient analysis (Protein, Carbs, Fats)
  - Micronutrient details (Vitamins, Minerals)
  - Portion size assessment
  - Personalized nutrition recommendations

### 📈 **Progress Tracking**
- Weight change history with dates
- Goal change timeline
- Visual progress display in sidebar
- Automatic progress logging on meal analysis

### 💾 **Persistent Memory**
- Chroma vector database for conversation memory
- Retrieves relevant past conversations
- Batched memory saves for efficiency (80% I/O reduction)
- Automatic context injection in responses

### ⚡ **Performance Optimized**
- Reduced context window (2048 tokens) for 20-30% faster responses
- Efficient memory batching (every 5 messages)
- Cached model loading
- Smart profile update detection

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────┐
│    Streamlit Web UI (app.py)               │
├─────────────────────────────────────────────┤
│    Profile Management → NLP Extraction    │
│              ↓                              │
│    LLM Layer (Ollama: gemma2:2b)          │
│    ├─ Profile Mode (2-3 sentences)         │
│    └─ Question Mode (5-8 sentences)        │
│              ↓                              │
│    Memory System (Chroma Vector DB)        │
│    ├─ Store conversations                  │
│    ├─ Similarity search (k=3)              │
│    └─ Batched saves                        │
│              ↓                              │
│    Persistent Storage                      │
│    ├─ user_profile.json                    │
│    └─ progress_history.json                │
└─────────────────────────────────────────────┘
```

---

## 📁 Project Structure

```
Personal-AI-Fitness-Coach/
├── app.py                          # 🎯 Main Streamlit application (PRODUCTION)
├── fitness_coach_crew.py           # Multi-agent CrewAI implementation
├── fitness_coach_with_memory.py    # CLI coach with memory system
├── simple_fitness_coach.py         # Lightweight CLI baseline
├── test_agent.py                   # Model verification script
├── generate_pdf_report.py          # Advanced PDF generator
├── generate_pdf_simple.py          # Simple PDF generator
├── requirements.txt                # Python dependencies
├── .gitignore                      # Git ignore rules
├── README.md                       # This file
├── user_profile.json              # User profile data (persistent)
├── progress_history.json          # Progress tracking data
└── fitness_memory/                # Chroma vector database
    └── (vector store files)
```

---

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Git
- **Ollama** (for local LLM)
  - Download from: https://ollama.ai
  - Pull model: `ollama pull gemma2:2b`

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/Personal-AI-Fitness-Coach.git
cd Personal-AI-Fitness-Coach
```

2. **Create virtual environment**
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Start Ollama** (in a separate terminal)
```bash
ollama serve
```

5. **Run the application**
```bash
# Web UI (Recommended)
streamlit run app.py

# CLI versions
python fitness_coach_with_memory.py
python simple_fitness_coach.py
```

6. **Access the app**
- Web UI: Open http://localhost:8501
- CLI: Follow terminal prompts

---

## 📖 Usage Guide

### **Profile Setup**
Provide your fitness profile info:
```
"Hi Coach, I am 23 years old, weigh 73 kg, height 5'9", 
goal is to gain muscle, I'm non-vegetarian with no gym equipment"
```

The coach extracts:
- Age: 23
- Weight: 73 kg
- Height: 5'9"
- Goal: Gain muscle / weight
- Diet: Non-Vegetarian
- Equipment: No gym equipment

### **Meal Analysis**
1. Upload meal photo
2. Describe meal items (e.g., "grilled chicken, brown rice, broccoli, olive oil")
3. Click "🔍 Analyze Meal Nutrition"
4. Get detailed nutrition breakdown

### **Sidebar Features**
- **Your Profile**: Real-time profile display
- **Reset Profile**: Clear all data and start fresh
- **📊 Progress**: View weight and goal history
- **Progress History**: Last 5 records with dates

### **Chat**
Ask questions about:
- Workout routines
- Diet and nutrition
- Fitness goals and progress
- Motivation and accountability

---

## 🔧 Configuration

### Modify LLM Settings
Edit `app.py` line 19:
```python
def load_llm():
    return ChatOllama(
        model="gemma2:2b",        # Change model
        temperature=0.6,           # Adjust creativity (0-1)
        num_ctx=2048              # Adjust context window
    )
```

### Change Memory Settings
Edit `app.py` line 262:
```python
# Batch memory saves every X messages
if st.session_state.message_count % 5 == 0:  # Change 5 to your preference
    vectorstore.add_texts(...)
```

---

## 📊 File Descriptions

| File | Purpose | Type |
|------|---------|------|
| **app.py** | Main Streamlit web interface | 🎯 Production |
| **fitness_coach_crew.py** | Multi-agent system (3 agents) | 🔧 Testing |
| **fitness_coach_with_memory.py** | CLI with vector memory | 🔧 Testing |
| **simple_fitness_coach.py** | Basic CLI baseline | 🔧 Testing |
| **test_agent.py** | Model verification | 🧪 Diagnostic |
| **generate_pdf_report.py** | Advanced PDF generator | 📄 Utils |
| **generate_pdf_simple.py** | Simple PDF generator | 📄 Utils |

---

## 🎓 How It Works

### Profile Extraction
Uses advanced regex patterns to extract from natural language:
- **Name**: "My name is Aravind" → Aravind
- **Age**: "I am 23 years old" → 23 (with validation)
- **Weight**: "73 kg" or "160 lbs" → converts to kg
- **Height**: "5'9"" or "170 cm" → stores format
- **Goal**: "gain muscle", "lose weight", "maintain fitness"
- **Diet**: "vegetarian", "vegan", "non-vegetarian"
- **Equipment**: "no gym", "dumbbells", "gym access"

### Memory System
- Converts conversations to embeddings
- Stores in Chroma vector database
- On new query: retrieves 3 most similar past conversations
- Injects context into LLM prompt
- Saves every 5 messages (batched for efficiency)

### Response Modes

**Profile Update Detection:**
- Checks for "update/profile" keyword + 2+ profile keywords
- Returns brief 2-3 sentence confirmation
- Saves changes to JSON and vector DB

**Question Mode:**
- Excludes profile update requests
- Includes retrieved memory context
- Provides 5-8 sentence personalized advice
- Checks for fitness/nutrition/motivation topics only

---

## 🚀 Deployment

### Local Deployment
Already set up! Just run `streamlit run app.py`

### Cloud Deployment (Streamlit Cloud)
1. Push code to GitHub
2. Go to https://streamlit.io/cloud
3. Connect GitHub repo
4. Deploy app
5. Set environment variables (if needed)

### Docker Deployment
Create `Dockerfile`:
```dockerfile
FROM python:3.9
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["streamlit", "run", "app.py"]
```

---

## 📈 Performance

| Metric | Value |
|--------|-------|
| Avg Response Time | 8-15 seconds |
| Context Window | 2048 tokens |
| Memory Overhead | 80% reduced (batched saves) |
| Model Size | 2B parameters (gemma2:2b) |
| Vector Search | k=3 similarity match |

---

## 🐛 Troubleshooting

### Ollama Not Connected
```bash
# Check if Ollama is running
ollama list

# Pull model if missing
ollama pull gemma2:2b

# Restart Ollama
ollama serve
```

### Model Too Slow
- Reduce `num_ctx` from 2048 to 1024
- Use lighter model (if available)
- Increase `temperature` for faster responses

### Profile Not Saving
- Check `user_profile.json` exists
- Verify write permissions in directory
- Restart Streamlit app

### Memory Issues
- Clear `fitness_memory/` folder
- Delete `progress_history.json` if corrupted
- Restart app

---

## 🔐 Security Notes

- ✅ All data stored locally (no external servers)
- ✅ Ollama runs on localhost:11434
- ✅ No API keys required
- ⚠️ Don't share `fitness_memory/` directory
- ⚠️ Keep profiles private

---

## 🤝 Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open Pull Request

---

## 📝 License

This project is licensed under the MIT License - see LICENSE file for details.

---

## 🙏 Acknowledgments

- **Streamlit** - Web framework
- **LangChain** - LLM orchestration
- **Ollama** - Local LLM runtime
- **Chroma** - Vector database
- **CrewAI** - Multi-agent system

---

## 📧 Contact & Support

For issues, questions, or suggestions:
- 📝 Open an Issue on GitHub
- 💬 Start a Discussion
- 🐛 Report Bugs

---

## 📚 Resources

- [Streamlit Docs](https://docs.streamlit.io)
- [LangChain Docs](https://python.langchain.com)
- [Ollama Models](https://ollama.ai)
- [Chroma Docs](https://docs.trychroma.com)

---

**Made with ❤️ by Aravind**

⭐ If you find this project helpful, please consider giving it a star!
