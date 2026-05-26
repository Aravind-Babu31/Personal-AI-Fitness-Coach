# Contributing to Personal AI Fitness Coach

We love your input! We want to make contributing to this project as easy and transparent as possible.

## 🎯 What We're Looking For

- Bug reports and fixes
- Feature suggestions and implementations
- Documentation improvements
- Performance optimizations
- New AI models integration
- UI/UX enhancements

## 🔄 Contribution Process

### 1. Fork the Repository
Click the **Fork** button on GitHub to create your own copy.

### 2. Create a Feature Branch
```bash
git checkout -b feature/your-feature-name
```

**Branch naming conventions:**
- `feature/add-something` - New features
- `fix/bug-description` - Bug fixes
- `docs/update-readme` - Documentation
- `perf/optimization-name` - Performance improvements

### 3. Make Your Changes
- Write clear, documented code
- Follow PEP 8 Python style guide
- Add comments for complex logic
- Test your changes locally

### 4. Commit with Clear Messages
```bash
git commit -m "Add: Clear description of changes"
```

**Commit message format:**
- `Add:` - New feature
- `Fix:` - Bug fix
- `Docs:` - Documentation
- `Refactor:` - Code improvement
- `Perf:` - Performance improvement
- `Test:` - Add/update tests

### 5. Push to Your Fork
```bash
git push origin feature/your-feature-name
```

### 6. Create a Pull Request
1. Go to original repository
2. Click **Pull Requests** → **New Pull Request**
3. Select your branch
4. Write detailed PR description:
   - What problem does it solve?
   - How does it work?
   - Testing performed?
   - Screenshots (if UI changes)

### 7. Code Review
Maintainers will review your PR. Be ready to:
- Address feedback
- Make requested changes
- Update PR if needed

## 📋 Pull Request Checklist

- [ ] Code follows style guidelines
- [ ] Self-review completed
- [ ] Comments added for complex code
- [ ] No new warnings generated
- [ ] Tests pass locally
- [ ] Dependencies are documented
- [ ] Documentation updated

## 🐛 Reporting Bugs

### Submit a Bug Report
Go to **Issues** → **New Issue** → **Bug Report**

Include:
- **Title**: Clear, descriptive bug title
- **Description**: What happened?
- **Steps to Reproduce**: Exact steps to trigger bug
- **Expected Behavior**: What should happen
- **Actual Behavior**: What actually happened
- **Environment**: 
  - OS (Windows/Mac/Linux)
  - Python version
  - Ollama version
  - Browser (if web UI)
- **Screenshots/Logs**: Error messages, stack traces

### Example Bug Report
```
Title: Meal analysis fails with special characters

Description: When describing meals with special characters (émojis, accents),
the meal analysis crashes.

Steps to Reproduce:
1. Upload meal photo
2. Enter description: "Café au lait with crème brûlée 🍰"
3. Click "Analyze Meal Nutrition"

Expected: Nutrition analysis displays
Actual: "ValueError: invalid character in description"

Environment:
- OS: Windows 11
- Python: 3.9.13
- Ollama: 0.1.48
```

## 💡 Suggesting Enhancements

Go to **Issues** → **New Issue** → **Feature Request**

Include:
- **Title**: Feature description
- **Problem**: What problem does it solve?
- **Solution**: How should it work?
- **Alternatives**: Other approaches considered?
- **Additional Context**: Screenshots, sketches, references

### Example Feature Request
```
Title: Add workout history export to CSV

Problem: Users can't export their workout history for record-keeping.

Solution: Add "Export History" button in sidebar that downloads:
- Workout plans provided
- Dates of recommendations
- User profile changes

This would help users:
- Track long-term progress
- Share with personal trainers
- Backup data locally
```

## 🎨 Code Style Guide

### Python Style (PEP 8)
```python
# ✅ Good
def calculate_macro_ratio(protein: float, carbs: float, fats: float) -> dict:
    """Calculate macro ratio percentages."""
    total = protein + carbs + fats
    return {
        "protein_ratio": (protein / total) * 100,
        "carbs_ratio": (carbs / total) * 100,
        "fats_ratio": (fats / total) * 100,
    }

# ❌ Avoid
def calc(p, c, f):  # Unclear names
    t = p + c + f
    return {"p": (p / t) * 100}  # Incomplete

# ✅ Good comments
def analyze_meal(description: str) -> str:
    """Analyze meal nutrition using LLM."""
    # Prepare nutrition analysis prompt
    prompt = f"Analyze: {description}"
    
    # Call LLM and get response
    response = llm.invoke(prompt)
    
    return response.content

# ❌ Avoid obvious comments
x = 10  # Set x to 10 (obvious!)
```

### Function Documentation
```python
def extract_age(text: str) -> int | None:
    """
    Extract age from text using regex patterns.
    
    Args:
        text: Input string containing age information
        
    Returns:
        Age as integer (5-100) or None if not found
        
    Examples:
        >>> extract_age("I am 23 years old")
        23
        >>> extract_age("no age info")
        None
        
    Raises:
        ValueError: If age is outside 5-100 range
    """
    # Implementation...
```

## 🧪 Testing

Before submitting:
```bash
# Test model connectivity
python test_agent.py

# Test individual components
python simple_fitness_coach.py

# Manual testing
streamlit run app.py
```

## 📚 Documentation

- Update **README.md** for user-facing changes
- Update **docstrings** for code changes
- Add **comments** for complex logic
- Create **CHANGELOG.md** entries for releases

## 🚀 Development Setup

```bash
# Clone fork
git clone https://github.com/YOUR_USERNAME/Personal-AI-Fitness-Coach.git
cd Personal-AI-Fitness-Coach

# Create virtual environment
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Mac/Linux

# Install dependencies
pip install -r requirements.txt

# Start Ollama in separate terminal
ollama serve

# Run app
streamlit run app.py
```

## 📊 Project Structure

```
Personal-AI-Fitness-Coach/
├── app.py                      # Main app - start here
├── fitness_coach_crew.py       # Multi-agent system
├── fitness_coach_with_memory.py # CLI with memory
├── simple_fitness_coach.py     # Basic CLI
├── test_agent.py               # Tests
├── requirements.txt            # Dependencies
├── README.md                   # User docs
├── CONTRIBUTING.md             # This file
├── LICENSE                     # MIT License
└── fitness_memory/             # Vector DB (git ignored)
```

## 🔧 Key Areas for Contribution

### Easy (Good for Beginners)
- [ ] Update README with more examples
- [ ] Add more regex patterns for profile extraction
- [ ] Improve error messages
- [ ] Add logging

### Medium (Intermediate)
- [ ] Add new LLM model support
- [ ] Improve meal analysis prompts
- [ ] Add unit tests
- [ ] Performance optimization

### Hard (Advanced)
- [ ] Multi-user support
- [ ] Web deployment optimization
- [ ] Advanced memory retrieval
- [ ] Real-time meal photo vision API

## 💬 Community Guidelines

- Be respectful and inclusive
- Provide constructive feedback
- Help others learn and grow
- Share knowledge and experience
- Report issues promptly
- Give credit where due

## 📞 Questions?

- 📝 Check existing Issues
- 💬 Start a Discussion
- 📧 Contact maintainers

---

## 🏆 Contributor Recognition

All contributors will be:
- Added to README contributors list
- Credited in releases
- Given appropriate roles in repository

### Top Contributors
```
🥇 Gold - 50+ contributions
🥈 Silver - 20+ contributions
🥉 Bronze - 10+ contributions
```

---

**Thank you for making this project better! 🙌**

---

*By contributing, you agree to release your contributions under the project's MIT License.*
